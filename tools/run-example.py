#!/usr/bin/env python3
"""Runs inside the toolbox container: execute examples of all languages, in parallel.

Reads a JSON list on stdin: {id, lang, code, chapter, file, save, console}.
Writes a JSON object: id -> {out, failed}. Called by tools/test-docs.py.

Examples with a file name, and console examples, share one folder per chapter and run in
order. All others run alone in an empty folder. SQL and Cypher examples run in a
transaction that is rolled back, so they never see each other's changes.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Lock

RDFLIB = Lock()       # its parser is not thread-safe

NAMES = {"python": "main.py", "java": "Main.java", "javascript": "main.js", "bash": "main.sh",
         "julia": "main.jl", "prolog": "main.pl", "html": "page.html", "markdown": "page.md",
         "xml": "data.xml", "latex": "doc.tex", "json": "data.json", "yaml": "data.yaml",
         "toml": "data.toml", "csv": "data.csv", "turtle": "data.ttl"}


def sh(cmd, cwd, stdin=None, env=None, timeout=100):
    p = subprocess.run(cmd, cwd=cwd, input=stdin, capture_output=True, text=True, timeout=timeout,
                       stdin=subprocess.DEVNULL if stdin is None else None,
                       env={**os.environ, **(env or {})})
    return p.returncode, p.stdout, p.stderr


def cut_trace(text):
    """Remove stack traces and version banners below the message."""
    keep = [l for l in text.split("\n")
            if not re.match(r"\s+at .*(:\d+\)?$|<anonymous>\)?$)|Node\.js v|node:internal|Stacktrace:|\s*\[\d+\] |\s*@ ", l)]
    # Julia orders this list differently on arm64 and amd64
    text = re.sub(r"^Closest candidates are:\n(?:  .*\n?)*", "", "\n".join(keep), flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", text).strip("\n")


def table(cols, rows):
    def cell(v):
        return "" if v is None else str(v).lower() if isinstance(v, bool) else str(v)
    body = [[cell(v) for v in r] for r in rows]
    w = [max([len(c)] + [len(r[i]) for r in body]) for i, c in enumerate(cols)]
    line = lambda vals: " | ".join(v.ljust(w[i]) for i, v in enumerate(vals)).rstrip()
    return "\n".join([line(cols), "-+-".join("-" * x for x in w)] + [line(r) for r in body]
                     + ([] if rows else ["(0 rows)"]))


def as_json(value):
    """Parsed data as JSON, one entry per line when it does not fit on one line."""
    one = json.dumps(value, default=str, ensure_ascii=False)
    if len(one) <= 72:
        return one
    if isinstance(value, dict):
        return "{\n" + ",\n".join(f"  {json.dumps(k, default=str)}: {json.dumps(v, default=str, ensure_ascii=False)}"
                                  for k, v in value.items()) + "\n}"
    if isinstance(value, list):
        return "[\n" + ",\n".join("  " + json.dumps(v, default=str, ensure_ascii=False) for v in value) + "\n]"
    return one


def run_command(cmd, cwd):
    code, out, err = sh(cmd, cwd)
    text = cut_trace("\n".join(x.rstrip("\n") for x in (out, err) if x)).replace(f"{cwd}/", "")
    return re.sub(r"(Premature end of data[^\n]*)\n\s*\^$", r"\1", text), code != 0


def run_html(name, code, cwd):
    if "<!DOCTYPE" not in code and "<html" not in code:      # a fragment: check it inside a page
        (cwd / name).write_text(f'<!DOCTYPE html>\n<html lang="en"><head><title>x</title></head><body>\n{code}</body></html>\n')
        shift = 2
    else:
        shift = 0
    _, _, err = sh(["tidy", "-qe", "--show-info", "no", name], cwd)
    # leaving out <html>, <head> and <body> is allowed by the standard
    msg = [re.sub(r"^line (\d+)", lambda m: f"line {int(m[1]) - shift}", l) for l in err.strip().split("\n")
           if l and not re.search(r"inserting implicit <(body|html|head)>", l)]
    return "\n".join(msg), bool(msg)


def run_latex(name, code, cwd):
    shift = "\\documentclass" not in code
    if shift:
        (cwd / name).write_text("\\documentclass{article}\\usepackage{amsmath}\\begin{document}\n" + code + "\\end{document}\n")
    rc, out, _ = sh(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", name], cwd)
    if rc:
        m = re.search(r"^! .*?^l\.\d+[^\n]*(?:\n +\S[^\n]*)?", out, re.M | re.S) or re.search(r"^! [^\n]*", out, re.M)
        text = re.sub(r"(^l\.|on input line )(\d+)", lambda k: f"{k[1]}{int(k[2]) - shift}", m.group(0), flags=re.M)
        return re.sub(r"\n(Type|See|Enter|\.\.\.| ).*?(?=\nl\.)", "\n", text, flags=re.S).replace("\n\n", "\n"), True
    _, text, _ = sh(["pdftotext", "-layout", name.replace(".tex", ".pdf"), "-"], cwd)
    lines = [l.strip() for l in text.replace("\f", "").split("\n") if l.strip()]
    if lines and lines[-1] == "1":        # page number
        lines.pop()
    return "\n".join(lines), False


def run_sql(name, code, cwd):
    rc, out, err = sh(["psql", "-h", "postgres", "-U", "tutor", "-d", "tutorial", "-X", "-q", "-v", "ON_ERROR_STOP=1",
                       "-P", "pager=off"], cwd, stdin="BEGIN;\n" + code + "\nROLLBACK;\n",
                      env={"PGOPTIONS": "-c search_path=uni,public"})
    text = "\n".join(l.rstrip() for l in (out + err).split("\n"))
    return text.strip("\n"), rc != 0


def run_cypher(name, code, cwd):
    import neo4j
    out = []
    with neo4j.GraphDatabase.driver("bolt://neo4j:7687", auth=("neo4j", "tutorial-pw"),
                                    notifications_min_severity="OFF") as d, d.session() as s:
        tx = s.begin_transaction()
        try:
            for stmt in re.split(r";\s*(?:\n|$)", code):
                if stmt.strip():
                    r = tx.run(stmt)
                    cols, rows = r.keys(), [list(x.values()) for x in r]
                    if cols:
                        out.append(table(cols, rows))
            tx.rollback()
        except neo4j.exceptions.Neo4jError as e:
            # the full list of possible continuations is long; keep the first three
            return re.sub(r"expected ((?:[^,\n]+, ){3})[^\n]*? or [^\n]*?(?= \(line)", r"expected \1...", e.message.replace("','", "comma")), True
    return "\n\n".join(out), False


def run_sparql(name, code, cwd):
    import rdflib
    g = rdflib.Graph()
    g.parse("/data/uni.ttl")
    try:
        r = g.query(code)
        if r.type == "ASK":
            return str(r.askAnswer).lower(), False
        if r.type == "CONSTRUCT":
            return r.graph.serialize(format="turtle").strip(), False
        return table([str(v) for v in r.vars], [[None if v is None else str(v) for v in row] for row in r]), False
    except Exception as e:  # noqa: BLE001 - every parser error is a result here
        return re.sub(r"\s+\(at char \d+\), \(", " (", str(e)).strip(), True


def run_turtle(name, code, cwd):
    import rdflib
    g = rdflib.Graph()
    try:
        g.parse(data=code, format="turtle")
        return f"{len(g)} triples", False
    except Exception as e:  # noqa: BLE001
        m = re.match(r"at line (\d+) of <>:\s*(.*?)\s*at \^ in:\s*(.*)", str(e), re.S)
        return (f"line {m.group(1)}: {m.group(2)}" if m else str(e).split("\n")[0]), True


def run_data(lang):
    def run(name, code, cwd):
        import csv
        import tomllib
        import yaml
        try:
            if lang == "json":
                return as_json(json.loads(code)), False
            if lang == "yaml":
                return as_json(yaml.safe_load(code)), False
            if lang == "toml":
                return as_json(tomllib.loads(code)), False
            rc, out, err = sh(["csvclean", "-a", name], cwd)
            if rc:
                return "\n".join(f"data row {r['line_number']}: {r['msg']}" for r in csv.DictReader(err.splitlines())), True
            return as_json(list(csv.DictReader(code.splitlines()))), False
        except (json.JSONDecodeError, yaml.YAMLError, tomllib.TOMLDecodeError) as e:
            return str(e).replace('"<unicode string>"', name), True
    return run


def run_markdown(name, code, cwd):
    return sh(["cmark-gfm", "-e", "table", name], cwd)[1].strip(), False


COMMAND = {"python": ["python3"], "java": ["java"], "javascript": ["node"], "bash": ["bash"],
           "julia": ["julia", "--startup-file=no", "--color=no"],
           "prolog": ["swipl", "--on-error=status", "-g", "halt"], "xml": ["xmllint", "--noout"]}
RUN = {"html": run_html, "latex": run_latex, "sql": run_sql, "cypher": run_cypher, "sparql": run_sparql,
       "turtle": run_turtle, "markdown": run_markdown, **{l: run_data(l) for l in ("json", "yaml", "toml", "csv")}}


def run_console(code, cwd):
    """Run each "$ command" and return the commands with their real output."""
    out = []
    env = {"HOME": str(cwd.parent), "GIT_AUTHOR_NAME": "Student", "GIT_AUTHOR_EMAIL": "student@uni.example",
           "GIT_COMMITTER_NAME": "Student", "GIT_COMMITTER_EMAIL": "student@uni.example",
           "GIT_AUTHOR_DATE": "2026-01-15T10:00:00Z", "GIT_COMMITTER_DATE": "2026-01-15T10:00:00Z"}
    for line in code.split("\n"):
        if line.startswith("$ "):
            p = subprocess.run(["bash", "-c", line[2:]], cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True, timeout=100, env={**os.environ, **env})
            out.append(line)
            if p.stdout.strip():
                out.append(cut_trace("\n".join(l.rstrip() for l in p.stdout.split("\n"))))
    return "\n".join(out), False


def run(b, folder):
    try:
        if b["console"]:
            return run_console(b["code"], folder)
        lang, name = b["lang"], b["file"] or NAMES.get(b["lang"], "query.txt")
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(b["code"])
        if b["save"]:
            return "", False
        if lang in ("sparql", "turtle"):
            with RDFLIB:
                return RUN[lang](name, b["code"], folder)
        if lang in RUN:
            return RUN[lang](name, b["code"], folder)
        if lang in COMMAND:
            return run_command(COMMAND[lang] + [name], folder)
        return "", False
    except Exception as e:  # noqa: BLE001 - report it for this example, keep the others
        return f"RUNNER: {type(e).__name__}: {e}", True


def main():
    blocks = json.load(sys.stdin)
    base = Path(tempfile.mkdtemp())
    chapters, single = {}, []
    for b in blocks:
        chapters.setdefault(b["chapter"], []).append(b) if b["file"] or b["console"] else single.append(b)

    def alone(b):
        d = base / f"b{b['id'].replace(':', '-')}"
        d.mkdir()
        return {b["id"]: run(b, d)}

    def in_order(item):
        d = base / item[0] / "project"
        d.mkdir(parents=True)
        return {b["id"]: run(b, d) for b in item[1]}

    with ThreadPoolExecutor(max(2, min(8, (os.cpu_count() or 4) - 2))) as ex:
        parts = [ex.submit(in_order, c) for c in chapters.items()] + [ex.submit(alone, b) for b in single]
        res = {k: {"out": o, "failed": f} for p in parts for k, (o, f) in p.result().items()}
    shutil.rmtree(base, ignore_errors=True)
    json.dump(res, sys.stdout)


if __name__ == "__main__":
    main()

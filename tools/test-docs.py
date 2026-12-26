#!/usr/bin/env python3
"""Run every example in docs/*.md in the pinned containers and check the printed output.

    docker compose up -d --build --wait     once, before the first test
    tools/test-docs.py                      check all chapters
    tools/test-docs.py 03 06                check some chapters
    tools/test-docs.py --update 03          write the real output into the document
    tools/test-docs.py --lang sql           one language only

A fenced block in one of the 18 languages is executed or validated.
    ```output after it     the example must succeed and print this text
    ```error after it      the example must fail with this message
    nothing after it       the example must succeed
A ```console block contains "$ command" lines and their output; both are checked.
Words after the language of a block:
    no-test      not executed
    volatile     executed, output not compared
    file=NAME    stored as NAME in a folder that the whole chapter shares, in order
    save         with file=NAME: stored only, a later ```console block uses it
Needs only Python 3.9 and Docker. Examples run in parallel (tools/run-example.py).
"""
import argparse
import json
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("python java javascript bash julia prolog html markdown xml latex sql sparql cypher "
         "json yaml toml csv turtle").split()
# four backticks let an example contain three
FENCE = re.compile(r"^(?P<f>`{3,})(?P<lang>\w+)(?P<flags>[^\n]*)\n(?P<code>.*?)^(?P=f)[ \t]*\n"
                   r"(?:\n?^```(?P<kind>output|error)\n(?P<out>.*?)^```[ \t]*\n)?", re.M | re.S)


def compose(*args, **kw):
    return subprocess.run(["docker", "compose", *args], cwd=ROOT, capture_output=True, text=True, **kw)


def load():
    """Load the small university data set into both databases."""
    jobs = [("exec", "-T", "postgres", "psql", "-q", "-U", "tutor", "-d", "tutorial", "-v", "ON_ERROR_STOP=1",
             "-f", "/data/uni.sql"),
            ("exec", "-T", "neo4j", "cypher-shell", "-u", "neo4j", "-p", "tutorial-pw", "-f", "/import/uni.cypher")]
    with ThreadPoolExecutor(2) as ex:
        for p in ex.map(lambda j: compose(*j), jobs):
            if p.returncode:
                sys.exit("cannot load the data; are the containers running?\n" + p.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("chapters", nargs="*")
    ap.add_argument("--update", action="store_true")
    ap.add_argument("--lang", action="append", choices=LANGS + ["console"])
    a = ap.parse_args()
    start = time.time()
    docs, jobs = {}, []
    for f in sorted((ROOT / "docs").glob("[0-9]*.md")):
        if a.chapters and f.name[:2] not in a.chapters:
            continue
        text = f.read_text()
        docs[f] = (text, [])
        for i, m in enumerate(FENCE.finditer(text)):
            flags = m["flags"].split()
            if m["lang"] not in LANGS + ["console"] or "no-test" in flags:
                continue
            if a.lang and m["lang"] not in a.lang:
                continue
            name = next((x[5:] for x in flags if x.startswith("file=")), None)
            docs[f][1].append((f"{f.name[:2]}:{i}", m, flags))
            jobs.append({"id": f"{f.name[:2]}:{i}", "lang": m["lang"], "code": m["code"], "chapter": f.name[:2],
                         "file": name, "save": "save" in flags, "console": m["lang"] == "console"})
    if any(j["lang"] in ("sql", "cypher") or j["console"] for j in jobs):
        load()
    p = compose("exec", "-T", "toolbox", "python3", "/opt/tools/run-example.py", input=json.dumps(jobs))
    if p.returncode:
        sys.exit("the toolbox failed; run: docker compose up -d --build --wait\n" + p.stderr)
    res = json.loads(p.stdout)

    bad = 0
    for f, (text, blocks) in docs.items():
        edits = []
        for key, m, flags in blocks:
            out, failed = res[key]["out"], res[key]["failed"]
            where = f"{f.name}:{text.count(chr(10), 0, m.start()) + 1} {m['lang']}"
            console = m["lang"] == "console"
            want = m["code"] if console else m["out"]
            if failed != (m["kind"] == "error"):
                bad += 1
                print(f"{'FAIL' if failed else 'SHOULD FAIL'} {where}\n{out[:900]}\n")
            elif want is not None and out.strip() != want.strip():
                if a.update:
                    edits.append((*m.span("code" if console else "out"), out.rstrip().lstrip("\n") + "\n"))
                elif "volatile" not in flags:
                    bad += 1
                    print(f"DIFF {where}\n--- document\n{want}--- real\n{out}\n")
        for s, e, new in reversed(edits):
            text = text[:s] + new + text[e:]
        if edits:
            f.write_text(text)
        print(f"{f.name}: {len(blocks)} examples, {len(edits)} outputs written")
    print(f"{len(jobs)} examples, {bad} problems, {time.time() - start:.0f} s")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

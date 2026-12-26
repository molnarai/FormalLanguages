#!/usr/bin/env python3
"""Category selection and side-by-side examples for the DokuWiki export (a filter).

    dokuwiki-category.py before CAT                    Markdown -> Markdown
    dokuwiki-category.py after CAT NAMESPACE PAGE      DokuWiki -> DokuWiki

CAT is all, programs, markup, query or data. "before" keeps what belongs to CAT, with the
rules of tools/hugo/static/categories.js:
    heading with a colored square     the section up to the next heading of that level
    heading with the scales sign      comparison; left out when one category is chosen
    paragraph, list item, table row that starts with squares
    table column whose header starts with a square
    code block, by its language, with the output or error block after it
"after" puts adjacent examples into table columns, adds links to the other versions of the
page, and protects inline code from DokuWiki's typography.
"""
import re
import sys

SQUARE = {"🟦": "programs", "🟩": "markup", "🟧": "query", "🟪": "data"}
LANGUAGE = {
    "python": "Python", "java": "Java", "javascript": "JavaScript", "bash": "Bash", "julia": "Julia", "prolog": "Prolog",
    "html": "HTML", "markdown": "Markdown", "xml": "XML", "latex": "LaTeX",
    "sql": "SQL", "sparql": "SPARQL", "cypher": "Cypher",
    "json": "JSON", "yaml": "YAML", "toml": "TOML", "csv": "CSV", "turtle": "Turtle"}
CATEGORY = {l: c for c, ls in {
    "programs": "python java javascript bash julia prolog", "markup": "html markdown xml latex",
    "query": "sql sparql cypher", "data": "json yaml toml csv turtle"}.items() for l in ls.split()}
CAPTION = {"output": "Result:", "error": "Error message:"}
PIPE = "\ue000"     # an escaped | inside a Markdown table cell
WIDE = 62           # longer lines do not fit into half a page


def squares(text):
    return {SQUARE[c] for c in text if c in SQUARE}


def leading(text):
    m = re.match(r"\s*([🟦🟩🟧🟪]+)", text)
    return squares(m.group(1)) if m else set()


def table(rows, cat):
    cells = [[c.strip() for c in re.sub(r"^\||\|$", "", r.strip()).split("|")] for r in rows]
    keep = [cat == "all" or not leading(h) or cat in leading(h) for h in cells[0]]
    out = []
    for n, r in enumerate(cells):
        own = leading(r[0]) if n > 1 else set()
        if cat != "all" and own and cat not in own:
            continue
        # DokuWiki reads an empty cell as a column span, so give it a blank
        out.append("| " + " | ".join(c or "\u00a0" for c, k in zip(r, keep) if k) + " |")
    return out


def before(text, cat):
    lines, out, stack, i = text.replace("\\|", PIPE).split("\n"), [], [], 0
    last_kept = True
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^(#{1,6})\s", line)
        if m:
            while stack and stack[-1][0] >= len(m.group(1)):
                stack.pop()
            own = {"compare"} if "⚖" in line else squares(line)
            if own:
                stack.append((len(m.group(1)), own))
        shown = cat == "all" or not stack or cat in stack[-1][1]
        block = [line]
        i += 1
        if line.startswith("```"):
            while not lines[i].startswith("```"):
                block.append(lines[i])
                i += 1
            block.append(lines[i])
            i += 1
            info = line[3:].split()
            code = info[0] if info else ""
            if code in CATEGORY:
                last_kept = cat in ("all", CATEGORY[code])
                shown = shown and last_kept
            elif code in CAPTION:
                shown = shown and last_kept
            else:
                last_kept = True
            block[0] = "```" + code
        elif line.startswith("|"):
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i])
                i += 1
            block = table(block, cat)
        elif line.strip() and not m:
            item = re.match(r"^\s*([-*+]|\d+\.)\s", line)
            while i < len(lines) and lines[i].strip() and not re.match(r"^(```|\||#|\s*([-*+]|\d+\.)\s)", lines[i]):
                block.append(lines[i])
                i += 1
            own = leading(line if not item else line[item.end():])
            shown = shown and (cat == "all" or not own or cat in own)
        if shown:
            out += block
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


def after(text, cat, namespace, page):
    one = r"<code (?:%s)>\n(?:(?!</code>).)*\n</code>\n"
    langs, results = "|".join(LANGUAGE), "|".join(CAPTION)
    run = re.compile(r"(?:^" + one % langs + r"(?:\n?^" + one % results + r")?\n?)+", re.M | re.S)

    def result(kind, body):
        return f"{CAPTION[kind]}<code text>\n{body}\n</code>" if kind else ""

    def columns(m):
        parts = re.findall(r"<code (" + langs + r")>\n(.*?)\n</code>\n(?:\n?<code (" + results
                           + r")>\n(.*?)\n</code>\n)?", m.group(0), re.S)
        out, row = [], []       # two examples in different languages share a table

        def flush():
            if len(row) == 2:
                out.append("^ " + " ^ ".join(LANGUAGE[p[0]] for p in row) + " ^\n| " + " | ".join(
                    f"<code {l}>\n{c}\n</code>" + result(k, o) for l, c, k, o in row) + " |\n")
            else:
                for l, c, k, o in row:
                    out.append(f"<code {l}>\n{c}\n</code>\n" + ("\n" + result(k, o) + "\n" if k else ""))
            row.clear()

        for p in parts:
            wide = max(len(x) for x in (p[1] + "\n" + p[3]).split("\n")) > WIDE
            if wide or any(p[0] == r[0] for r in row):
                flush()
            row.append(p)
            if wide or len(row) == 2:
                flush()
        flush()
        return "\n".join(out) + "\n"

    # protect code blocks while the running text is changed
    text = run.sub(columns, text)
    text = re.sub(r"<code (?:output|error|console)>", "<code text>", text)
    parts = re.split(r"(<code\b[^>]*>\n.*?\n</code>)", text, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"(\[\[[^\]|]*\|)''(.+?)''\]\]", r"\1\2]]", parts[i])   # no markup in link labels
        parts[i] = re.sub(r"<(https?://[^>\s]+)>", r"\1", parts[i])                      # plain addresses become links
        parts[i] = re.sub(r"''(.+?)''(?!')", lambda m: "''%%" + m.group(1) + "%%''", parts[i])
    text = "".join(parts).replace(PIPE, "|")

    links = []
    for v, label in [("all", "all categories")] + [(c, f"{s} {c} only") for s, c in SQUARE.items()]:
        target = f"{namespace}:{page}" if v == "all" else f"{namespace}:{v}:{page}"
        links.append(f"**{label}**" if v == cat else f"[[{target}|{label}]]")
    head, sep, rest = text.partition(" ======\n")
    return head + sep + "\nThis page for: " + " · ".join(links) + "\n" + rest


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("before", "after"):
        sys.exit(__doc__)
    source = sys.stdin.read()
    sys.stdout.write(before(source, sys.argv[2]) if sys.argv[1] == "before" else after(source, *sys.argv[2:5]))

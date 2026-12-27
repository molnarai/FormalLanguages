---
title: "7. Tools of the trade"
description: "Editors, linters, formatters, validators, REPLs and playgrounds: let programs find your mistakes."
weight: 7
---

# 7. Tools of the trade

> **Reading paths.** Read 7.1 first, then any of sections 7.2 to 7.5. Web
> developer: 🟩 🟦 🟪. Data analyst: 🟧 🟪. Full survey: all four.

## 7.1 Concepts

Because formal languages have exact rules, programs can check them. Let them.
A tool finds a missing bracket in a millisecond.

| Tool | What it does | Does it run your text? |
|------|--------------|------------------------|
| **Code editor** | Colors the parts of the text, completes names, marks errors while you type | No |
| **Validator** | Says whether a text follows the grammar | No |
| **Linter** | Also finds valid but suspicious places | No |
| **Formatter** | Rewrites the layout in a uniform style; the meaning stays | No |
| **REPL** | Reads one line, evaluates it, prints the result, and waits for the next | Yes |
| **Playground** | A web page to try a language without installing it | Yes |

REPL stands for *read, evaluate, print, loop*.

### A code editor, not a word processor

A word processor stores fonts and page layout with the text, and replaces plain
quotes with curly ones. A code editor stores only the characters of the text
([chapter 1](01-what-is-a-formal-language.md#what-is-a-text-file)).
Common choices are Visual Studio Code, the JetBrains editors, Vim and Emacs.

The first thing to look at is the **color**. If half of the text suddenly has the
color of a string, a quote is missing.

Three settings help with [characters you cannot see](02-syntax-and-strictness.md#characters-you-cannot-see).
Most code editors have them:

- **Show whitespace.** Spaces appear as small dots, tabs as arrows.
- **Insert spaces for the Tab key.** The key then writes two or four spaces instead
  of a tab character.
- **Line endings.** Choose LF or CRLF for a file. Visual Studio Code shows the
  current choice at the bottom right of the window.

### The command line

Most tools here are started from a **terminal**. The line after `$` is what you
type, without the `$`. The lines below are the answer.

```console
$ echo "print('Hello, Hana')" > hello.py
$ python3 hello.py
Hello, Hana
```

`>` writes the output into a file. The second command runs that file.

### Playgrounds

| Category | Page | Languages |
|----------|------|-----------|
| 🟦 | <https://pythontutor.com> | Python, Java, JavaScript, shown step by step |
| 🟦 | <https://swish.swi-prolog.org> | Prolog |
| 🟩 | <https://validator.w3.org> | HTML check |
| 🟩 | <https://spec.commonmark.org/dingus/> | Markdown |
| 🟩 | <https://www.overleaf.com> | LaTeX, needs an account |
| 🟧 | <https://dbfiddle.uk> | SQL in many database systems |
| 🟧 | <https://query.wikidata.org> | SPARQL on the data of Wikidata |
| 🟪 | <https://jsonlint.com> | JSON |

Whatever you paste into a public page leaves your computer. Never paste
passwords or personal data.

### Questions for the core sections

1. How do I check a text without running it?
2. How do I format it?
3. Where can I try something quickly?

## 7.2 🟦 Programs core

| Language | Check | Format | Try |
|----------|-------|--------|-----|
| Python | `ruff check` | `ruff format` | `python3` |
| Java | `javac -Xlint` | `google-java-format` | `jshell` |
| JavaScript | `node --check`, ESLint | Prettier | `node`, browser console |
| Bash | `bash -n`, `shellcheck` | `shfmt` | the terminal itself |
| Julia | JET.jl | JuliaFormatter.jl | `julia` |
| Prolog | messages while loading | none in common use | `swipl` |

**Check.** This program is valid, and it even runs. The linter still finds
something:

File `report.py`:

```python file=report.py
import json
grades = {'Hana':4.0,'Amara':3.7}
for name in grades:
      average = grades[name]
      print( name,average )
```
```output
Hana 4.0
Amara 3.7
```
```console
$ ruff check --output-format concise report.py
report.py:1:8: F401 [*] `json` imported but unused
Found 1 error.
[*] 1 fixable with the `--fix` option.
```

`F401` is the number of the rule. Unused imports are harmless, but they are
often the trace of an unfinished change.

**Format.** The formatter shows what it would change, or changes it:

```console
$ ruff format --quiet report.py
$ cat report.py
import json

grades = {"Hana": 4.0, "Amara": 3.7}
for name in grades:
    average = grades[name]
    print(name, average)
```

Never argue about spaces again: agree on a formatter.

**Shell scripts** deserve a linter more than most languages, because they fail
quietly:

File `clean.sh`:

```bash file=clean.sh save
dir=$1
rm -r $dir/old
```
```console
$ shellcheck --shell=bash --format=gcc clean.sh
clean.sh:2:7: note: Double quote to prevent globbing and word splitting. [SC2086]
```

If `dir` contains a space, the unquoted version deletes something else. If it
is empty, it tries to delete `/old`.

**Try.** In a REPL you see the value of every line at once. This is Python:

```text
$ python3
>>> grades = [3.3, 3.3, 4.0]
>>> max(grades)
4.0
>>> len(grades)
3
>>> exit()
```

## 7.3 🟩 Markup core

| Language | Check | Format | Try |
|----------|-------|--------|-----|
| HTML | W3C validator, `tidy` | Prettier, `tidy -i` | any browser |
| Markdown | markdownlint | Prettier | preview in the editor |
| XML | `xmllint --noout` | `xmllint --format` | browser |
| LaTeX | the compiler, ChkTeX | `latexindent` | Overleaf |

**Check.** This page has a typical slip:

File `page.html`:

```html file=page.html save
<!DOCTYPE html>
<html lang="en">
<head><title>CS301</title></head>
<body>
<h1>Databases</h2>
<img src="room.png">
</body>
</html>
```
```console
$ tidy -qe page.html
line 5 column 1 - Warning: missing </h1> before </h2>
line 5 column 14 - Warning: discarding unexpected </h2>
line 6 column 1 - Warning: <img> lacks "alt" attribute
```

The first group of messages belongs to one mistake, `</h2>` in place of `</h1>`.
The last is no syntax error but a service to readers: the image has no
alternative text (`alt`).

**Format.** XML is often written by programs, all in one line. A formatter makes
the tree visible:

```console
$ echo '<course id="CS301"><title>Databases</title><credits>3</credits></course>' > course.xml
$ xmllint --format course.xml
<?xml version="1.0"?>
<course id="CS301">
  <title>Databases</title>
  <credits>3</credits>
</course>
```

**Try.** Open an HTML file in the browser, change it in the editor, reload.
Pressing F12 opens the developer tools, where you can edit the page live. These
changes disappear when you reload.

## 7.4 🟧 Query core

| Language | Check | Format | Try |
|----------|-------|--------|-----|
| SQL | SQLFluff, `EXPLAIN` | SQLFluff, pgFormatter | `psql`, `sqlite3`, DBeaver |
| SPARQL | the server's error message | query forms such as YASGUI | Wikidata query service |
| Cypher | `EXPLAIN` | Neo4j Browser | `cypher-shell`, Neo4j Browser |

**Check.** `EXPLAIN` lets the database read a query, verify all names and plan
it, without running it. A wrong table is found immediately:

```sql
EXPLAIN SELECT name FROM students;
```
```error
ERROR:  relation "students" does not exist
LINE 1: EXPLAIN SELECT name FROM students;
                                 ^
```

**Try without a server.** SQLite is a small database system inside many other
programs, among them Python. The name `:memory:` creates a database that
disappears at the end:

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE course (id TEXT, credits INTEGER)")
db.execute("INSERT INTO course VALUES ('CS301', 3), ('CS101', 4)")
for row in db.execute("SELECT * FROM course ORDER BY credits"):
    print(row)
```
```output
('CS301', 3)
('CS101', 4)
```

**Protect the data.** Try changes inside a transaction. `ROLLBACK` undoes
everything since `BEGIN`:

```sql no-test
BEGIN;
DELETE FROM enrollment WHERE student_id = 8;
SELECT count(*) FROM enrollment;   -- as expected?
ROLLBACK;                          -- or COMMIT to keep it
```

**Look at the first rows.** `LIMIT 10` answers most questions about an unknown
table faster than its documentation does.

## 7.5 🟪 Data core

| Language | Check | Format | Look inside |
|----------|-------|--------|-------------|
| JSON | `python3 -m json.tool` | the same, or `jq .` | `jq` |
| YAML | `yamllint` | Prettier | convert it to JSON |
| TOML | Taplo | Taplo | convert it to JSON |
| CSV | `csvclean` | `csvformat` | a spreadsheet, `csvlook` |
| Turtle | `riot --validate` | `riot --formatted=ttl` | a graph viewer |

**Check and format** are one step for JSON, since only valid text can be
formatted:

```console
$ echo '{"id":"CS301","topics":["SQL","SPARQL"]}' > course.json
$ python3 -m json.tool course.json
{
    "id": "CS301",
    "topics": [
        "SQL",
        "SPARQL"
    ]
}
$ echo '{"id":"CS301","topics":["SQL","SPARQL"}' > broken.json
$ python3 -m json.tool broken.json
Expecting ',' delimiter: line 1 column 39 (char 38)
```

**YAML** has valid texts that are traps. The linter knows them:

File `course.yaml`:

```yaml file=course.yaml save
course: CS301
open: yes
course: CS450
```
```console
$ yamllint -d relaxed course.yaml
course.yaml
  3:1       error    duplication of key "course" in mapping  (key-duplicates)
```

The second `course` would silently replace the first.

**CSV** becomes readable as a table:

```console
$ head -n 4 /data/courses.csv | csvlook
| course_id | title                       | credits | dept | instructor_id |
| --------- | --------------------------- | ------- | ---- | ------------- |
| CS101     | Introduction to Programming |       4 | CS   |             1 |
| CS201     | Data Structures             |       4 | CS   |             1 |
| CS301     | Databases                   |       3 | CS   |             3 |
```

> **Careful with spreadsheets.** A spreadsheet program changes a CSV file when it
> saves it: leading zeros vanish, and texts that look like dates become dates.
> Look at a copy.

## 7.6 ⚖️ Similarities and differences

| Tool | 🟦 Programs | 🟩 Markup | 🟧 Query | 🟪 Data |
|------|------------|----------|---------|--------|
| Validator | compiler, `--check` | W3C validator, `xmllint` | `EXPLAIN` | parser, schema |
| Linter | Ruff, ESLint, ShellCheck | HTML Tidy, markdownlint | SQLFluff | `yamllint` |
| Formatter | Ruff, Prettier | Prettier, `xmllint` | SQLFluff | `jq`, Prettier |
| REPL | yes | browser tools | database shell | `jq` on a file |
| Safe to try? | mostly; programs can delete files | yes | only in a transaction | yes, on a copy |

## 7.7 Common errors and debugging

- **`command not found`.** The tool is not installed, or its folder is not in the
  search path `PATH`. Open a new terminal after an installation.
- **`No such file or directory`.** The terminal is in another folder. `pwd` shows
  where you are, `ls` what is there, and `cd` changes the folder.
- 🟦 **The linter finds hundreds of problems.** Format first, then begin with the
  rules about errors and ignore those about style.
- 🟩 **Fixing messages from the bottom up.** One wrong tag causes many messages.
  Repair the first one and check again.
- 🟧 **`DELETE` without `WHERE`.** It removes all rows. Write the condition as a
  `SELECT` first.
- 🟪 **A tool rewrote the file.** A formatter may drop comments or sort keys. Keep
  the original under version control ([chapter 9](09-good-habits.md)).

## 7.8 Practice exercises

- **E7.1** Install a code editor. Open a file in one language of each category you read,
  and note what the colors mean.
- 🟦 **E7.2** Start a REPL and compute the average of `3.3`, `3.7` and `4.0`.
- 🟩 **E7.3** Check the page of your university in the W3C validator. Read the first
  message.
- 🟧 **E7.4** Create the table `course` in SQLite from Python, as in 7.4, and add a query
  for the sum of all credits.
- 🟪 **E7.5** Which mistakes does this YAML text have? Decide yourself, then ask
  `yamllint`: `a: 1`, `b:2`, `a: 3`, each in its own line.

Solutions are in [appendix A](10-solutions.md#chapter-7).

## 7.9 Advanced (optional)

### 🟦 Check automatically

Editors can format on every save. Teams go further and let a server run the
linter and the tests on every change, which is called **continuous
integration** (CI). Every example in this tutorial is executed that way.

### 🟩 Convert between formats

The program Pandoc converts between Markdown, HTML, LaTeX, Word and many
others. One source, several documents: this tutorial is written in Markdown and
published as a website and as a wiki.

### 🟧 Read a plan

`EXPLAIN` shows how a query would be executed. `Seq Scan` means that the
database reads the whole table:

```sql
EXPLAIN (COSTS OFF)
SELECT name FROM student WHERE email = 'hana@uni.example';
```
```output
                  QUERY PLAN
----------------------------------------------
 Seq Scan on student
   Filter: (email = 'hana@uni.example'::text)
(2 rows)
```

For large tables, an index avoids this.

### 🟪 Small transformations with jq

`jq` can filter and rebuild JSON on the command line:

```console
$ echo '[{"id":"CS101","credits":4},{"id":"CS301","credits":3}]' > courses.json
$ jq -c '[.[] | select(.credits > 3) | .id]' courses.json
["CS101"]
```

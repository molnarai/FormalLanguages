---
title: "9. Good habits"
description: "Version control, tests, documentation, reproducible examples and plain text: habits that work in every language."
weight: 9
---

# 9. Good habits

> **Reading paths.** Read 9.1 first, then any of sections 9.2 to 9.5. Web
> developer: 🟩 🟦 🟪. Data analyst: 🟧 🟪. Full survey: all four.

## 9.1 Concepts

Languages come and go. These habits stay useful:

1. **Plain text.** Keep your work in files that any editor can open.
2. **Small steps.** Write a few lines, run them, look, continue.
3. **Version control.** Record every working state, so that you can go back.
4. **Tests.** Write down what must be true, and let the computer check it.
5. **Documentation.** Explain *why*. The text itself shows *what*.
6. **Primary sources.** Look into the official documentation before you trust a
   ten-year-old forum answer.

Type examples yourself rather than pasting them. It is slower, and that is the
point: your eyes and fingers learn the punctuation. Pasted text may also bring
invisible or curly characters.

### Version control in five commands

Git records snapshots of a folder, called **commits**. It works for all formal
languages alike, because all of them are plain text.

```console
$ git init --quiet
$ echo "SELECT name FROM student" > list.sql
$ git add list.sql
$ git commit --quiet -m "List all students"
$ echo "SELECT name FROM student ORDER BY name" > list.sql
$ git diff
diff --git a/list.sql b/list.sql
index ced0b53..ff338b7 100644
--- a/list.sql
+++ b/list.sql
@@ -1 +1 @@
-SELECT name FROM student
+SELECT name FROM student ORDER BY name
$ git commit --quiet -a -m "Sort the list by name"
$ git log --oneline
58d151c Sort the list by name
ae79784 List all students
```

`git diff` shows the change since the last commit: `-` marks the old line, `+`
the new one. To bring back the last committed version of a file, use
`git restore list.sql`.

A good commit message completes the sentence "This change will ...": *sort the
list by name*, not *changes* or *final version 2*.

### What does not belong into version control

- Passwords and access keys. Once pushed, they must be considered public.
- Personal data, such as real grades.
- Files that a program can create again from the others.

List such files in a file named `.gitignore`, and Git will leave them alone.

### Reproducible examples

Somebody else, or you next year, should get the same result. Write down the
versions of the software, keep the input data with the program, and note the
one command that runs everything.

### Where the rules are written

| Category | Sources |
|----------|---------|
| 🟦 | <https://docs.python.org/3/>, <https://developer.mozilla.org> (JavaScript), <https://docs.julialang.org> |
| 🟩 | <https://html.spec.whatwg.org>, <https://commonmark.org>, <https://www.w3.org/TR/xml/> |
| 🟧 | <https://www.postgresql.org/docs/>, <https://www.w3.org/TR/sparql11-query/>, <https://neo4j.com/docs/cypher-manual/current/> |
| 🟪 | <https://www.json.org>, <https://yaml.org/spec/>, <https://toml.io>, <https://www.w3.org/TR/turtle/> |

### Questions for the core sections

1. What does a good comment look like?
2. Which layout is usual?
3. How do I test it?

## 9.2 🟦 Programs core

**Comments** explain reasons. The first comment below repeats the program, the
second one helps:

```python
credits = 3
credits = credits + 1      # add 1 to credits
credits = credits + 1      # the lab counts as one extra credit
```

**Names** replace many comments. Compare `x = y / z` with
`average = total / count`.

**Layout.** Leave it to a formatter. Keep functions short enough to see them
whole.

**Tests** are small programs that call your functions with known answers:

```python
def average(grades):
    """Mean of all known grades, or None if there are none."""
    known = [g for g in grades if g is not None]
    return sum(known) / len(known) if known else None

assert average([3.0, 4.0]) == 3.5
assert average([4.0, None]) == 4.0      # a missing grade is not zero
assert average([]) is None              # a new student
print("all tests passed")
```
```output
all tests passed
```

Test the ordinary case, the empty case and the odd case. When you find an
error, write the test that shows it *before* you repair it.

The text in triple quotes is a **docstring**. Tools display it as the
documentation of the function.

## 9.3 🟩 Markup core

**Comments** in HTML are visible to everybody who views the source of the page.
Write no secrets into them.

**Layout.** One element per line, children indented by two spaces. In LaTeX and
Markdown, start each sentence in a new line if you use version control. The
output stays the same, and a diff shows single sentences instead of whole
paragraphs.

**Meaning first.** Choose the element by what a part *is*, not by how it looks:

```html
<nav><a href="index.html">Home</a></nav>
<main>
  <h1>Databases</h1>
  <p><strong>New room:</strong> Hall 5.</p>
  <img src="map.png" alt="Map with the way to Hall 5">
</main>
```

**Tests.** Validate the page, follow every link once, enlarge the text to 200
percent, and use the page with the keyboard alone. These four checks take
three minutes.

## 9.4 🟧 Query core

**Comments** name the question that a query answers, and unusual decisions:

```sql
-- Average grade per program, for the annual report.
-- Current enrollments have no grade yet; avg() ignores them.
SELECT s.program,
       count(e.grade)         AS grades,
       round(avg(e.grade), 2) AS average
FROM student s
JOIN enrollment e ON e.student_id = s.student_id
GROUP BY s.program
ORDER BY s.program;
```
```output
     program      | grades | average
------------------+--------+---------
 Computer Science |      8 |    2.99
 Data Science     |     11 |    3.74
 Statistics       |      1 |    3.00
(3 rows)
```

**Layout.** One clause per line, keywords in capitals, one column per line if
there are more than two or three. Name the columns; `SELECT *` breaks programs
when somebody adds a column.

**Tests** for queries compare numbers that must agree. Every grade belongs to
exactly one program, so the sum over all programs must equal the total:

```sql
SELECT (SELECT count(grade) FROM enrollment) AS total,
       (SELECT sum(n) FROM (
            SELECT count(e.grade) AS n
            FROM student s
            JOIN enrollment e ON e.student_id = s.student_id
            GROUP BY s.program) AS p)        AS over_programs;
```
```output
 total | over_programs
-------+---------------
    20 |            20
(1 row)
```

If the numbers differ, a join has lost or doubled rows.

**Keep queries in files**, under version control, not only in the history of a
database tool.

## 9.5 🟪 Data core

**Comments** are possible in YAML, TOML and Turtle. JSON and CSV have none, so
describe the data in a separate file, usually called `README`: the meaning of
each field, its unit, its source and its date.

```toml
# Limits for the registration period, set by the faculty in 2025
[limits]
max_credits = 18      # per term
min_credits = 6       # below this, students count as part-time
```

**Layout.** One record per line or a formatted tree, always in the same order.
Then a diff shows which record changed.

**Choices that prevent trouble:**

- UTF-8 as the encoding, always.
- Dates as `2026-01-15`.
- One spelling for each key, and one way to say "missing".
- Units in the name: `weight_kg`, not `weight`.
- Raw data stays unchanged. Corrections go into a new file, made by a program.

**Tests** check a file before it is used:

```python
import csv
with open("/data/courses.csv", newline="") as f:
    courses = list(csv.DictReader(f))

assert len(courses) == 10
ids = [c["course_id"] for c in courses]
assert len(ids) == len(set(ids)), "duplicate course_id"
assert all(1 <= int(c["credits"]) <= 6 for c in courses)
print(len(courses), "courses checked")
```
```output
10 courses checked
```

## 9.6 ⚖️ Similarities and differences

| Habit | 🟦 Programs | 🟩 Markup | 🟧 Query | 🟪 Data |
|-------|------------|----------|---------|--------|
| Comment | the reason for a line | sparingly, they are public | the question answered | a README beside the file |
| Layout | formatter | indent by nesting | one clause per line | one record per line |
| Test | `assert`, test functions | validator, keyboard, links | control totals | counts, uniqueness, ranges |
| Biggest risk | untested special cases | works only for some readers | silent loss of rows | silent change of values |
| Official source | language documentation | HTML standard, MDN | manual of your database | the specification |

## 9.7 Common errors and debugging

- **`final_v2_new.py`.** Copies with version names become a maze. Use Git.
- **One commit per month.** Commit every working step. A small commit is easy to
  understand and easy to undo.
- **A password in a commit.** Deleting the line does not help, since the history
  keeps it. Change the password at once.
- 🟦 **Comments that lie.** The program was changed and the comment was not. Change
  both or delete the comment.
- 🟩 **Tested in one browser on one screen.** Try a phone.
- 🟧 **A query without a date.** "All students" means something else next year.
  Write the period into the query.
- 🟪 **Correcting data by hand.** Nobody can repeat or check it. Write a small
  program.

## 9.8 Practice exercises

- **E9.1** Create a Git repository with one file from each category you read. Change one
  file, look at the diff, and commit.
- **E9.2** Rewrite these commit messages: `fix`, `stuff`, `asdf`.
- 🟦 **E9.3** Write three `assert` lines for a function `credits_total(courses)` that adds
  the credits of a list of courses.
- 🟩 **E9.4** Use a page of your choice with the keyboard only. Where do you get lost?
- 🟧 **E9.5** Add a comment to the query of exercise E5.5 that states the
  question and one assumption.
- 🟪 **E9.6** Write a README for `students.csv`, which has the columns `student_id`,
  `name`, `email`, `program` and `start_year`.

Solutions are in [appendix A](10-solutions.md#chapter-9).

## 9.9 Advanced (optional)

### 🟦 Pin the versions

A program that works today may fail with next year's libraries. Python projects
list exact versions in a file such as `requirements.txt`, with lines like
`rdflib==7.6.0`. Containers go further and fix the whole system. The examples
of this tutorial are run in such containers; see [appendix B](11-setup.md).

### 🟩 Documentation as code

Keep documentation as Markdown in the same repository as the program. It is
changed in the same commit, reviewed in the same way, and published
automatically.

### 🟧 Change a database step by step

Tables change too. *Migrations* are numbered SQL files, each with one change.
Every copy of the database runs the files it has not seen, and all of them end
up in the same state.

### 🟪 Data with a history

Git is made for text of moderate size. For large or binary data, keep the files
in a data store and record their checksum in the repository:

```console
$ sha256sum /data/courses.csv | cut -c 1-16
d790638051e50e0e
```

If a single character of the file changes, the checksum changes completely.

## Where to go from here

You can now recognize the parts of a formal language you have never seen: its
tokens, its delimiters, its comments, its strictness and its messages. Choose
one language and go deep. The companion tutorials cover
[SQL, SPARQL and Cypher](https://database-tutorial.molnar.ai) and
[Julia](https://julia-tutorial.molnar.ai).

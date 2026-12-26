---
title: "B. Setup and versions"
description: "How to run the examples: in the browser, with your own installation, or in the containers of this tutorial."
weight: 11
---

# B. Setup and versions

You can read the tutorial without installing anything. To try the examples,
choose one of three ways.

## In the browser

The [table of playgrounds](07-tools.md#playgrounds) lists
a web page for most languages. For HTML and JavaScript, your browser is enough.

## On your computer

Install only what your categories need:

| Category | Smallest useful set |
|----------|---------------------|
| 🟦 | Python from <https://www.python.org>, and a code editor |
| 🟩 | A browser and a code editor |
| 🟧 | Nothing beyond Python: it contains the database SQLite |
| 🟪 | Python reads JSON, TOML and CSV without additions |

Most SQL examples run in SQLite after you create the tables. Its messages have
other words than those shown here, which come from PostgreSQL.

## In the containers of this tutorial

The repository <https://github.com/molnarai/FormalLanguages> contains a
description of all systems in fixed versions. With Docker installed:

```text
git clone https://github.com/molnarai/FormalLanguages
cd FormalLanguages
docker compose up -d --build --wait
docker compose exec toolbox bash
```

The last command opens a terminal in which all command-line languages are
available. The data files are in `/data`. Every example of the tutorial was run
there, and the results you see are the real output.

| Language | System and version used here |
|----------|------------------------------|
| 🟦 Python | CPython 3.12 |
| 🟦 Java | OpenJDK 21 |
| 🟦 JavaScript | Node.js 18 |
| 🟦 Bash | GNU Bash 5.2 |
| 🟦 Julia | Julia 1.11 |
| 🟦 Prolog | SWI-Prolog 9.0 |
| 🟩 HTML | checked with HTML Tidy 5.6 |
| 🟩 Markdown | cmark-gfm 0.29 |
| 🟩 XML | libxml2 2.9 (`xmllint`) |
| 🟩 LaTeX | pdfTeX, TeX Live 2023 |
| 🟧 SQL | PostgreSQL 18 |
| 🟧 SPARQL | rdflib 7.6 |
| 🟧 Cypher | Neo4j 2026.11 |
| 🟪 JSON, TOML | the parsers of Python 3.12 |
| 🟪 YAML | PyYAML 6.0 |
| 🟪 CSV | csvkit 2.0 (`csvclean`) and Python |
| 🟪 Turtle | rdflib 7.6 |

Results shown below JSON, YAML, TOML and CSV examples are the parsed data,
written as JSON. Results below Turtle examples are the number of statements.
Messages are shown as they are, except that file paths are shortened and the
internal part of stack traces is left out.

## The data

All examples use one invented university: 8 students, 4 instructors, 10 courses
and 26 enrollments. A student without an email address and enrollments without a
grade are there on purpose. The same data set is used in the companion tutorial
[Declarative Query Languages](https://database-tutorial.molnar.ai).

| Table | Columns |
|-------|---------|
| `student` | `student_id`, `name`, `email`, `program`, `start_year` |
| `instructor` | `instructor_id`, `name`, `dept` |
| `course` | `course_id`, `title`, `credits`, `dept`, `instructor_id` |
| `prerequisite` | `course_id`, `prereq_id` |
| `enrollment` | `student_id`, `course_id`, `term`, `grade` |

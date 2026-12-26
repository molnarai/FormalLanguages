---
title: "8. How the categories work together"
description: "One small application with JSON, SQL, Python and HTML, and what happens at the borders between them."
weight: 8
---

# 8. How the categories work together

> **Reading paths.** This chapter builds one application from all four
> categories. Each section can be read alone; to run the application you need
> the files of all of them. Show all categories if you want to follow along.

## 8.1 Concepts

Real applications are written in several languages at once. Each does what it
is good at. Our example produces a grade report for the dean:

```mermaid
flowchart LR
  J["🟪 grades.json<br>data"] --> P["🟦 report.py<br>program"]
  P <--> S["🟧 report.sql<br>query"]
  H["🟩 template.html<br>markup"] --> P
  P --> R["report.html"]
```

| File | Language | Job |
|------|----------|-----|
| 🟪 `grades.json` | JSON | brings the grades from another system |
| 🟧 `schema.sql`, `report.sql` | SQL | store the grades and compute averages |
| 🟩 `template.html` | HTML | defines the page, with gaps for the results |
| 🟦 `report.py` | Python | connects the others |

### Borders

Between two languages there is a border, and values must be translated when they
cross it. The same name has a different notation on each side:

| Language | Written form of the name |
|----------|--------------------------|
| JSON | `"Dana O'Neil"` |
| SQL | `'Dana O''Neil'` |
| HTML | `Dana O'Neil`, but `R&amp;D` for `R&D` |
| Python | `"Dana O'Neil"` |

**The rule for all borders:** never glue values into a text of another language
yourself. Use the function that knows its rules. Most security holes in web
applications began with an ignored border.

### Questions for the core sections

1. What is the job of this language in the application?
2. What goes in, and what comes out?
3. What has to be observed at the border?

## 8.2 🟦 Programs core

**Job.** The program is the glue. It reads the data, fills the database, asks
the question and writes the page.

File `report.py`:

```python file=report.py save
import html
import json
import sqlite3
from pathlib import Path

# data -> program
rows = json.loads(Path("grades.json").read_text())

# program -> database
db = sqlite3.connect(":memory:")
db.executescript(Path("schema.sql").read_text())
db.executemany(
    "INSERT INTO grade VALUES (:student, :course, :grade)",
    rows,
)

# database -> program
result = db.execute(Path("report.sql").read_text()).fetchall()

# program -> markup
lines = []
for course, students, average in result:
    lines.append(
        f"<tr><td>{html.escape(course)}</td>"
        f"<td>{students}</td><td>{average}</td></tr>"
    )
page = Path("template.html").read_text()
page = page.replace("<!-- ROWS -->", "\n      ".join(lines))
Path("report.html").write_text(page)

print(f"{len(rows)} grades, {len(result)} courses")
```

**In and out.** Three files go in, one comes out. The program contains no data
and hardly any markup.

**At the borders.** Three lines do the translation:

- `json.loads` turns the JSON text into Python lists and dictionaries.
- `:student` and the other names with a colon are **parameters**. The database
  receives the values separately and never reads them as SQL.
- `html.escape` replaces `&`, `<` and `>` by their escaped forms.

This is what goes wrong without a parameter:

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE grade (student TEXT, grade REAL)")

name = "Dana O'Neil"
db.execute(f"INSERT INTO grade VALUES ('{name}', 3.7)")
```
```error
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    db.execute(f"INSERT INTO grade VALUES ('{name}', 3.7)")
sqlite3.OperationalError: near "Neil": syntax error
```

The apostrophe in the name ended the SQL text. An attacker would choose a more
harmful name.

## 8.3 🟩 Markup core

**Job.** The template defines the page. It works without the program: open it
in a browser, and you see an empty table.

File `template.html`:

```html file=template.html save
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Grade report</title>
</head>
<body>
  <h1>Average grades</h1>
  <table>
    <thead>
      <tr><th>Course</th><th>Students</th><th>Average</th></tr>
    </thead>
    <tbody>
      <!-- ROWS -->
    </tbody>
  </table>
</body>
</html>
```

**In and out.** The program replaces the comment `<!-- ROWS -->` with table
rows. The result is again an ordinary HTML page.

**At the border.** Text that comes from data must be escaped. The course is
called *R&D Management*, and in HTML it has to be written like this:

```html
<table>
  <tr><td>R&amp;D Management</td><td>2</td><td>3.5</td></tr>
</table>
```

If a name contained `<script>` and was not escaped, the browser would execute
it. This attack is called cross-site scripting.

`<meta charset="utf-8">` names the character encoding. Without it, `é` or `ő`
may appear as two strange characters.

## 8.4 🟧 Query core

**Job.** The database stores the grades and computes. The first file defines the
table:

File `schema.sql`:

```sql file=schema.sql save
CREATE TABLE grade (
    student TEXT NOT NULL,
    course  TEXT NOT NULL,
    grade   REAL CHECK (grade BETWEEN 0 AND 4)
);
```

The second one asks the question:

File `report.sql`:

```sql file=report.sql save
SELECT course,
       count(*)             AS students,
       round(avg(grade), 2) AS average
FROM grade
WHERE grade IS NOT NULL
GROUP BY course
ORDER BY average DESC;
```

**In and out.** Single grades go in, one row per course comes out. Python could
compute the averages as well. For five grades it makes no difference; for five
million, the database is faster, and the data need not be moved.

**At the border.** The `CHECK` is a guard. If the JSON file contains the grade
`37`, the program stops with an error instead of printing a wrong average.

**Why separate files?** An SQL file has the right colors in the editor, can be
checked by a linter, and can be tried in a database shell without the program.

## 8.5 🟪 Data core

**Job.** The data comes from another system, perhaps written in another
language and run by other people. JSON is the agreed form.

File `grades.json`:

```json file=grades.json
[
  {"student": "Hana Sato",   "course": "Databases",      "grade": 4.0},
  {"student": "Amara Osei",  "course": "Databases",      "grade": 3.7},
  {"student": "Dana O'Neil", "course": "R&D Management", "grade": 3.7},
  {"student": "Ben Carter",  "course": "R&D Management", "grade": 3.3},
  {"student": "Chen Li",     "course": "R&D Management", "grade": null}
]
```

**In and out.** A list of objects with the same three keys. `null` says that
there is no grade yet. It becomes `None` in Python and `NULL` in SQL, and the
query leaves it out.

**At the border.** Neither the apostrophe nor `&` is special in JSON, so they
are written as they are. Only `"` and `\` would need a backslash. The receiving
side must check what it reads: are all keys there, is every grade a number?

The same data in CSV would be shorter, but `null` and an empty text would look
the same, and all grades would arrive as text.

## 8.6 ⚖️ Similarities and differences

With all five files in one folder, the application runs:

```console
$ ls
grades.json
report.py
report.sql
schema.sql
template.html
$ python3 report.py
5 grades, 2 courses
$ grep '<td>' report.html
      <tr><td>Databases</td><td>2</td><td>3.85</td></tr>
      <tr><td>R&amp;D Management</td><td>2</td><td>3.5</td></tr>
$ tidy -qe report.html && echo valid
valid
```

Follow the name *R&D Management* through the application:

| Step | Language | Notation | Translated by |
|------|----------|----------|---------------|
| 1 | 🟪 JSON | `"R&D Management"` | |
| 2 | 🟦 Python | `R&D Management` | `json.loads` |
| 3 | 🟧 SQL | a value, never part of the text | the parameter `:course` |
| 4 | 🟦 Python | `R&D Management` | `fetchall` |
| 5 | 🟩 HTML | `R&amp;D Management` | `html.escape` |

| | 🟦 Programs | 🟩 Markup | 🟧 Query | 🟪 Data |
|-|------------|----------|---------|--------|
| Job | connect, decide | present | store, compute | transport |
| Can be replaced by | another language | another template | another database | another source |
| Can be tested alone by | a test with small data | browser, validator | database shell | parser, schema |

The parts depend on each other only through agreements: the keys in the JSON
file, the columns of the query and the marker in the template. As long as these
stay, each part can change on its own.

## 8.7 Common errors and debugging

- **Where is the error?** Look at the values at every border. Print what the
  program read, what the query returned, and look at the source of the page.
  The first border with a wrong value shows the guilty part.
- **Error messages from another language.** A Python program can fail with an SQL
  message. Read which parser speaks, then look at the text it received.
- 🟦 **`FileNotFoundError`.** File names are relative to the folder in which the
  program was *started*, not to the folder of the program.
- 🟩 **The page shows `&amp;amp;`.** The text was escaped twice.
- 🟧 **Text glued into the query.** It works until the first apostrophe. Use
  parameters.
- 🟪 **Strange characters such as `Ã©`.** One side wrote UTF-8, the other read
  something else. Use UTF-8 everywhere.

## 8.8 Practice exercises

- **E8.1** Name the languages involved when you order a book on a website. Which borders
  does the title of the book cross?
- 🟦 **E8.2** Let the program also print the course with the best average.
- 🟩 **E8.3** Add a paragraph with the date of the report to the template. What has to
  change in the program?
- 🟧 **E8.4** Change the query so that only courses with at least two grades appear.
- 🟪 **E8.5** Add a grade of `37` to the JSON file. Predict what happens, then try it.
- 🟪 **E8.6** Which agreement is broken if the other system renames `course` to
  `title`? Who notices, and when?

Solutions are in [appendix A](10-solutions.md#chapter-8).

## 8.9 Advanced (optional)

### 🟦 The other half: JavaScript in the browser

Our page is finished before anybody opens it. Many applications send the JSON
data to the browser, and a script builds the page there. The computation looks
familiar:

```javascript
const grades = [
  { course: "Databases", grade: 4.0 },
  { course: "Databases", grade: 3.7 },
  { course: "R&D Management", grade: 3.7 },
];
const byCourse = Map.groupBy
  ? Map.groupBy(grades, g => g.course)
  : grades.reduce((m, g) => m.set(g.course,
      [...(m.get(g.course) ?? []), g]), new Map());

for (const [course, list] of byCourse) {
  const sum = list.reduce((s, g) => s + g.grade, 0);
  console.log(course, (sum / list.length).toFixed(2));
}
```
```output
Databases 3.85
R&D Management 3.70
```

`Map.groupBy` is recent, so the program checks whether it exists and otherwise
groups by hand.

### 🟩 Template languages

Replacing a comment is enough for one gap. Real projects use a template
language such as Jinja, which has loops and escapes automatically. It is a
further formal language inside HTML.

### 🟧 One question, one place

If the average is computed in the query *and* in the program, the two will
differ one day, for instance in the treatment of missing grades. Decide for one
place.

### 🟪 APIs

When the other system is reachable over the network, the file is replaced by a
request to a web address that returns JSON. Such an interface is called an
**API**. The agreement about keys and types is then usually published in a
description format named OpenAPI, which is written in YAML or JSON.

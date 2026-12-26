---
title: "3. Case sensitivity and naming"
description: "Where Grade and grade are the same and where they are not, in languages, data, file names and URLs, and how to choose names."
weight: 3
---

# 3. Case sensitivity and naming

> **Reading paths.** Read 3.1 first, then any of sections 3.2 to 3.5. Web
> developer: 🟩 🟦 🟪. Data analyst: 🟧 🟪. Full survey: all four.

## 3.1 Concepts

A language is **case-sensitive** where it treats `Grade` and `grade` as two
different things, and **case-insensitive** where it treats them as one. The
question has no single answer per language. Ask it separately for:

- **keywords**, such as `if` or `SELECT`,
- **names** chosen by an author, such as variables, tables and tags,
- **data**, the text stored in strings, files and databases.

Data is almost always case-sensitive. "Hana" and "hana" are different texts,
unless somebody explicitly asks for a comparison that ignores case.

### Case beyond the language

| Where | Rule |
|-------|------|
| Domain names | Case-insensitive: `Example.org` is `example.org` |
| URL paths | Generally case-sensitive: `/Courses` and `/courses` may be two pages |
| Files on Linux | Case-sensitive: `Data.csv` and `data.csv` can exist side by side |
| Files on macOS and Windows | Case-insensitive by default, but the spelling is kept |

The last two rows cause a classic failure. A program that opens `Data.csv`,
although the file is called `data.csv`, works on a laptop with macOS or Windows
and fails on a Linux server.

### Naming conventions

Names cannot contain spaces in most languages. Four conventions join words:

| Convention | Example | Typical use |
|------------|---------|-------------|
| `camelCase` | `startYear` | Variables in Java and JavaScript |
| `PascalCase` | `CourseCatalog` | Classes and types |
| `snake_case` | `start_year` | Variables in Python and Julia, columns in SQL |
| `UPPER_CASE` | `MAX_CREDITS` | Constants, environment variables |

A fifth, `kebab-case` as in `start-year`, is common in HTML, CSS and URLs. It is
impossible in most programming languages, where `start-year` means a
subtraction.

### Questions for the core sections

1. Is case significant in keywords?
2. Is it significant in names?
3. Is it significant in data, and how do I compare without regard to case?
4. Which naming convention is usual?

## 3.2 🟦 Programs core

| Language | Keywords | Names | Usual convention |
|----------|----------|-------|------------------|
| Python | sensitive | sensitive | `snake_case`, classes in `PascalCase` |
| Java | sensitive | sensitive | `camelCase`, classes in `PascalCase` |
| JavaScript | sensitive | sensitive | `camelCase`, classes in `PascalCase` |
| Bash | sensitive | sensitive | `snake_case`, environment variables in `UPPER_CASE` |
| Julia | sensitive | sensitive | `snake_case` or joined words, types in `PascalCase` |
| Prolog | sensitive | **the first letter decides the kind** | `snake_case` atoms, `PascalCase` variables |

All six are case-sensitive throughout. A wrong capital gives an unknown name:

```python
grade = 4.0
print(Grade)
```
```error
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(Grade)
          ^^^^^
NameError: name 'Grade' is not defined. Did you mean: 'grade'?
```

```javascript
const grade = 4.0;
Console.log(grade);
```
```error
main.js:2
Console.log(grade);
^

ReferenceError: Console is not defined
```

Python even suggests the right spelling. Its constants are written `True`,
`False` and `None`, with a capital, unlike `true` in Java, JavaScript, Bash and
Julia.

**Data.** Strings are compared letter by letter. To ignore case, bring both
sides to the same case first:

```python
print("Hana" == "hana")
print("Hana".casefold() == "hana".casefold())
print(sorted(["chen", "Ben", "amara"]))
```
```output
False
True
['Ben', 'amara', 'chen']
```

The last line is a surprise with a reason: capital letters have smaller
character codes than small ones, so `B` sorts before `a`.

**Capitalization with a meaning.** In Prolog, a name with a capital letter is a
variable. A small letter makes it a constant, called an atom:

```prolog
grade(hana, 4.0).
grade(ben, 3.3).

:- grade(hana, G), writeln(G).
:- forall(grade(Hana, G), writeln(Hana-G)).
```
```output
4.0
hana-4.0
ben-3.3
```

In the second question, `Hana` is a variable and matches every student.

## 3.3 🟩 Markup core

| Language | Tags or commands | Attributes and names | Usual convention |
|----------|------------------|----------------------|------------------|
| HTML | insensitive | names insensitive; values of `id` and `class` sensitive | lowercase |
| Markdown | has no keywords | link labels insensitive | file names in lowercase |
| XML | sensitive | sensitive | fixed by the document type |
| LaTeX | sensitive | sensitive | lowercase commands |

`<P>` and `<p>` are the same HTML element, and the convention is lowercase:

```html
<P>Databases</p>
```

In XML the same line does not match:

```xml
<P>Databases</p>
```
```error
data.xml:1: parser error : Opening and ending tag mismatch: P line 1 and p
<P>Databases</p>
                ^
```

LaTeX commands that differ only in case are different commands. `\large` and
`\Large` are two font sizes, and `\Section` does not exist:

```latex
\Section{Databases}
```
```error
! Undefined control sequence.
l.1 \Section
            {Databases}
```

**Data.** The text between the tags keeps its case. To *show* capitals, leave
the text as it is and change its appearance in the style sheet, with
`text-transform: uppercase`.

**Values that are sensitive after all.** A link to `#Grades` does not find
`id="grades"`. The page jumps nowhere, and there is no message.

## 3.4 🟧 Query core

| Language | Keywords | Names | Usual convention |
|----------|----------|-------|------------------|
| SQL | insensitive | insensitive unless quoted, depends on the system | keywords in `UPPER_CASE`, names in `snake_case` |
| SPARQL | insensitive, except `a` | sensitive | keywords in `UPPER_CASE`, properties in `camelCase` |
| Cypher | insensitive | sensitive | keywords and link types in `UPPER_CASE`, labels in `PascalCase` |

**Keywords.** `select`, `SELECT` and `Select` are the same. Capitals are a habit
that helps the reader to tell keywords from names.

**Names in SQL.** An unquoted name has no case of its own. PostgreSQL turns it
into lowercase:

```sql
SELECT NAME, Program FROM Student WHERE student_id = 8;
```
```output
   name    |     program
-----------+------------------
 Hana Sato | Computer Science
(1 row)
```

Double quotes switch this off. The name must then match exactly:

```sql
SELECT "Name" FROM student WHERE student_id = 8;
```
```error
ERROR:  column "Name" does not exist
LINE 1: SELECT "Name" FROM student WHERE student_id = 8;
               ^
HINT:  Perhaps you meant to reference the column "student.name".
```

> **Depends on the system.** The SQL standard folds names to uppercase, and
> Oracle does so. PostgreSQL folds to lowercase. In MySQL the case of *table*
> names matters on Linux and not on Windows. Lowercase names without quotes
> avoid all of these differences.

**Names in SPARQL and Cypher** are sensitive, and a wrong case is *no error*. A
graph database cannot know that you did not mean a label it has never seen:

```sparql
PREFIX : <http://example.org/uni#>
SELECT ?name
WHERE { ?s a :student ; :name ?name }
```
```output
name
----
(0 rows)
```
```cypher
MATCH (s:student)
RETURN s.name AS name
```
```output
name
----
(0 rows)
```

The data uses `:Student`. If a graph query returns nothing, check the case
first.

**Data.** In PostgreSQL and in both graph databases, `=` distinguishes case.
Each language has a function to remove it:

```sql
SELECT name = 'hana sato'        AS exact,
       lower(name) = 'hana sato' AS lowered
FROM student WHERE student_id = 8;
```
```output
 exact | lowered
-------+---------
 f     | t
(1 row)
```
```sparql
PREFIX : <http://example.org/uni#>
SELECT ?name
WHERE {
  ?s a :Student ; :name ?name .
  FILTER (LCASE(?name) = "hana sato")
}
```
```output
name
---------
Hana Sato
```
```cypher
MATCH (s:Student)
WHERE toLower(s.name) = 'hana sato'
RETURN s.name AS name
```
```output
name
---------
Hana Sato
```

In SQL this also depends on the system. A database has a **collation**, a set of
rules for comparing and sorting text. The default collations of MySQL and SQL
Server ignore case, so there `'Hana' = 'hana'` is true.

## 3.5 🟪 Data core

| Language | Keywords | Keys and names | Usual convention |
|----------|----------|----------------|------------------|
| JSON | `true`, `false`, `null` only in lowercase | sensitive | `camelCase` or `snake_case` |
| YAML | `true`, `True` and `TRUE` are accepted | sensitive | `snake_case` or `camelCase` |
| TOML | `true`, `false` only in lowercase | sensitive | `snake_case` or `kebab-case` |
| CSV | none | headers: the reading program decides | `snake_case` headers |
| Turtle | `a`, `true`, `false` in lowercase; `PREFIX` in any case | sensitive | classes in `PascalCase`, properties in `camelCase` |

**Keywords.** Python programmers often write this by mistake:

```json
{"enrolled": True}
```
```error
Expecting value: line 1 column 14 (char 13)
```

**Keys.** Two spellings are two keys, and both survive:

```json
{"grade": 4.0, "Grade": 3.3}
```
```output
{"grade": 4.0, "Grade": 3.3}
```

A program that looks for `Grade` will not see `grade`. The parser has no reason
to complain.

**Data.** A data format never changes the case of a value. Whether `cs301` and
`CS301` mean the same course is decided by the program that reads them. Decide
on one spelling when the data is *written*.

## 3.6 ⚖️ Similarities and differences

| Question | 🟦 Programs | 🟩 Markup | 🟧 Query | 🟪 Data |
|----------|------------|----------|---------|--------|
| Keywords | sensitive | HTML insensitive, others sensitive | insensitive | sensitive, YAML relaxed |
| Names | sensitive | HTML insensitive, others sensitive | SQL insensitive, others sensitive | sensitive |
| Data | sensitive | sensitive | sensitive, or by collation | sensitive |
| Wrong case gives | an error | HTML nothing, XML an error | SQL often nothing, graphs an empty result | a missing key |
| Convention | `snake_case` or `camelCase` | lowercase | `UPPER_CASE` keywords | the consumer's convention |

Languages outside this tutorial add more variants. Fortran, Ada and Pascal
ignore case. PHP distinguishes it in variables but not in function names. In
Go, a capital first letter makes a name visible to other packages.

One rule works everywhere: **write every name exactly as it was defined, and
define names in lowercase where you can choose.**

## 3.7 Common errors and debugging

- **It works on my machine.** A file name with the wrong case fails only after
  the move to a Linux server. Compare the names letter by letter.
- 🟦 **`NameError` or `is not defined`.** Compare the name in the message with the
  line that defines it.
- 🟩 **A style is not applied.** Class names in the page and in the style sheet
  differ in case.
- 🟧 **An empty result without an error.** Check labels, properties and text values
  against the stored data.
- 🟪 **Joining two files finds few matches.** One file has `cs301`, the other
  `CS301`, or a value ends in a space.

## 3.8 Practice exercises

- **E3.1** Write *number of enrolled students* in all five conventions of 3.1.
- **E3.2** `HTTPS://Example.ORG/Courses` and `https://example.org/courses`: which parts
  are certainly equivalent, and which may differ?
- 🟦 **E3.3** What does Python print for `sorted(["b", "A", "a", "B"])`? How do you sort
  without regard to case?
- 🟩 **E3.4** Which of these are the same in HTML, and which in XML: `<br>`, `<BR>`,
  `<Br>`?
- 🟧 **E3.5** Write an SQL query that finds all students whose name contains `ha`, in any
  case.
- 🟪 **E3.6** A file has the keys `StudentID`, `student_id` and `studentId`. How many
  different keys does a JSON parser see?

Solutions are in [appendix A](10-solutions.md#chapter-3).

## 3.9 Advanced (optional)

### Case is not simple

Changing case is a question of natural language, not of arithmetic on character
codes. German `ß` becomes `SS`. In Turkish, the capital of `i` is `İ`, with a
dot.

### 🟦 Lowercase or casefold

```python
print("Straße".upper())
print("STRASSE".lower() == "Straße".lower())
print("STRASSE".casefold() == "Straße".casefold())
```
```output
STRASSE
False
True
```

`lower` is made for display, `casefold` for comparison.

### 🟩 Why XHTML disappeared

Around 2000, HTML was reformulated as XML, with strict lowercase tags. A single
error made a browser show a message instead of the page. Authors and browsers
returned to forgiving HTML, but the lowercase habit remained.

### 🟧 Choose the collation in the query

PostgreSQL lets a query name the collation for one comparison. `"C"` compares
character codes:

```sql
SELECT w FROM (VALUES ('chen'), ('Ben'), ('amara')) AS t(w)
ORDER BY w COLLATE "C";
```
```output
   w
-------
 Ben
 amara
 chen
(3 rows)
```
```sql
SELECT w FROM (VALUES ('chen'), ('Ben'), ('amara')) AS t(w)
ORDER BY w COLLATE "en-x-icu";
```
```output
   w
-------
 amara
 Ben
 chen
(3 rows)
```

### 🟪 Duplicate keys

The JSON standard only recommends that keys be unique. Most parsers keep the
last value and drop the others silently:

```json
{"grade": 3.3, "grade": 4.0}
```
```output
{"grade": 4.0}
```

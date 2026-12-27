---
title: "1. What is a formal language?"
description: "Syntax and semantics, grammars and parsers, and a first valid text in each of the four categories."
weight: 1
---

# 1. What is a formal language?

> **Reading paths.** Read 1.1 first, then any of sections 1.2 to 1.5. Web
> developer: 🟩 🟦 🟪. Data analyst: 🟧 🟪. Full survey: all four.

## 1.1 Concepts

"Can you maybe send me the list of students, the ones from last year?" A person
understands this sentence, although it is vague and not quite grammatical. A
computer needs the same request in a language without vagueness:

> `SELECT name FROM student WHERE start_year = 2025;`

A **formal language** has a precise set of rules that decides, for every
possible text, whether the text belongs to the language or not. There is no
"almost correct". Python, HTML, SQL and JSON are formal languages. English and
Hungarian are natural languages.

### What is a text file?

All languages in this tutorial are written in **text files**. A text file is a
sequence of characters: letters, digits, punctuation, spaces and line breaks.
It contains nothing else, no fonts, no colors, no page layout.

| File | What is stored | Can a parser for Python or JSON read it? |
|------|----------------|------------------------------------------|
| Text file | Only the characters | Yes |
| Word document | The words, and also fonts, styles, margins and images | No |
| PDF document | Pages: which sign stands at which position | No |

A Word document that shows `print("Hello")` on the screen is therefore not a
Python program. Write formal languages in a *code editor*, which saves plain text
([chapter 7](07-tools.md#a-code-editor-not-a-word-processor)).

The end of the file name, such as `.py`, `.html`, `.csv` or `.txt`, tells people
and programs which language to expect. It does not change the content. All of
these are text files, and the same editor opens them all.

### Two questions about every text

| Term | Question | Example of a violation |
|------|----------|------------------------|
| **Syntax** | Is the form valid? | `SELCT name FROM student`: no such keyword |
| **Semantics** | What does the valid form mean? | `SELECT shoe_size FROM student`: well formed, but there is no such column |

A famous English sentence shows the difference: "Colorless green ideas sleep
furiously." The syntax is perfect. The meaning is missing.

### Grammar and parser

A **grammar** is the list of rules that defines the valid texts. This one
defines a tiny language of course codes such as `CS301` and `MATH210`:

```text
course-code = department number
department  = letter letter | letter letter letter letter
number      = digit digit digit
letter      = "A" | "B" | ... | "Z"
digit       = "0" | "1" | ... | "9"
```

Read `=` as "consists of" and `|` as "or". By these rules `CS301` is valid.
`cs301`, `CS 301` and `CS31` are not, and no friendly intention changes that.

A **parser** is the program that applies the grammar. It first cuts the text
into **tokens**, the words and symbols of the language, and then combines them
into a tree. If it cannot, it reports a **syntax error**.

```mermaid
flowchart LR
  A["Text<br>grade >= 3.7"] --> B["Tokens<br>grade, >=, 3.7"]
  B --> C["Tree<br>compare(grade, 3.7)"]
  C --> D["Meaning<br>true or false"]
  B -. "rule broken" .-> E["Syntax error"]
```

### Four categories

This tutorial sorts 18 languages by the job they were made for.

| Category | You write down | Languages |
|----------|----------------|-----------|
| 🟦 Programs | steps or rules that compute something | Python, Java, JavaScript, Bash, Julia, Prolog |
| 🟩 Markup | a document and the role of each part | HTML, Markdown, XML, LaTeX |
| 🟧 Query | a question to a database | SQL, SPARQL, Cypher |
| 🟪 Data | facts, for storage or exchange | JSON, YAML, TOML, CSV, Turtle |

Two more words help to describe them. An **imperative** language says *how* to
do something, step by step. A **declarative** language says *what* is wanted
and leaves the steps to the computer. Query languages are declarative; Python,
Java and Bash are mainly imperative. A **domain-specific language** (DSL) is
built for one narrow task, as SQL is for tables. Python is a *general-purpose*
language.

### Questions for the core sections

Each core section of this chapter answers three questions:

1. What is the language for?
2. What does a small valid text look like?
3. Who reads the text, and what happens then?

All examples use one small university: students, courses, instructors and
enrollments with a term and a grade.

## 1.2 🟦 Programs core

**What for.** A program computes: it reads input, decides, repeats, and
produces a result.

**A small valid text.** Hana's average grade in Python:

```python
grades = [3.3, 3.3, 4.0]        # Hana Sato
average = sum(grades) / len(grades)

if average >= 3.5:
    print("honors", round(average, 2))
else:
    print("regular", round(average, 2))
```
```output
honors 3.53
```

The program has data (`grades`), a computation (`sum`, `/`) and a decision
(`if`). Only programs have all three.

**Who reads it.** An *interpreter* reads the text and executes it at once
(Python, Bash). A *compiler* first translates the whole text into another form
(Java). JavaScript and Julia engines compile while the program runs. For the
author, one difference counts: a compiler checks the whole text before anything
happens.

The traditional first program prints a greeting. The languages differ in how
much text they demand around it:

```python
print("Hello, Hana")
```
```output
Hello, Hana
```
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, Hana");
    }
}
```
```output
Hello, Hana
```
```javascript
console.log("Hello, Hana");
```
```output
Hello, Hana
```
```bash
echo "Hello, Hana"
```
```output
Hello, Hana
```
```julia
println("Hello, Hana")
```
```output
Hello, Hana
```
```prolog
:- initialization(main).
main :- writeln('Hello, Hana').
```
```output
Hello, Hana
```

Prolog is the odd one out. Its programs consist of facts and rules, and running
one means asking whether something follows from them.

> **See also.** Prolog facts look like 🟪 data and its goals like 🟧 queries. It
> is listed here because it can express any computation.

## 1.3 🟩 Markup core

**What for.** Markup adds structure to a text. *Tags* or symbols between the
words say "this is a heading", "this is a list item". Markup does not compute.

**A small valid text.** A page about one course in HTML:

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>CS301</title>
  </head>
  <body>
    <h1>Databases</h1>
    <p>Taught by <em>Kavya Rao</em>, 3 credits.</p>
  </body>
</html>
```

`<h1>` opens an element and `</h1>` closes it. `lang="en"` is an *attribute*, a
named value inside a tag.

**Who reads it.** A browser parses the text into a tree and draws the tree on
the screen. Another program can read the same tree aloud. The markup says what
a part *is*. How it looks is decided elsewhere, in a style sheet.

The same course in the other languages:

```markdown
# Databases

Taught by *Kavya Rao*, 3 credits.
```
```xml
<course id="CS301">
  <title>Databases</title>
  <instructor>Kavya Rao</instructor>
  <credits>3</credits>
</course>
```
```latex
\documentclass{article}
\begin{document}
\section*{Databases}
Taught by \emph{Kavya Rao}, 3 credits.
\end{document}
```

Markdown is made to be readable without any conversion, and is usually
converted to HTML. LaTeX typesets printed documents. XML has no fixed set of
tags: the authors of a document type define their own.

> **See also.** XML often stores 🟪 data rather than documents. It is taught here
> because its syntax is that of HTML, only stricter.

## 1.4 🟧 Query core

**What for.** A query describes the data you want from a database.

**A small valid text.** Who got at least 3.7 in CS301?

```sql
SELECT s.name, e.grade
FROM enrollment e
JOIN student s ON s.student_id = e.student_id
WHERE e.course_id = 'CS301' AND e.grade >= 3.7
ORDER BY e.grade DESC;
```
```output
    name    | grade
------------+-------
 Hana Sato  |   4.0
 Amara Osei |   3.7
(2 rows)
```

The query does not say how to search. It contains no loop and no order of
steps.

**Who reads it.** The database server parses the query, checks that the tables
and columns exist, plans the fastest way to the answer, and runs the plan.

The same question to two databases that store graphs instead of tables:

```sparql
PREFIX : <http://example.org/uni#>
SELECT ?name ?grade
WHERE {
  ?e :course :CS301 ;
     :student ?s ;
     :grade ?grade .
  ?s :name ?name .
  FILTER (?grade >= 3.7)
}
ORDER BY DESC(?grade)
```
```output
name       | grade
-----------+------
Hana Sato  | 4.0
Amara Osei | 3.7
```
```cypher
MATCH (s:Student)-[e:ENROLLED_IN]->
      (:Course {id: 'CS301'})
WHERE e.grade >= 3.7
RETURN s.name AS name, e.grade AS grade
ORDER BY grade DESC
```
```output
name       | grade
-----------+------
Hana Sato  | 4.0
Amara Osei | 3.7
```

SPARQL asks RDF data, which consists of three-part statements. Cypher asks a
property graph and draws the pattern it looks for: `(node)-[link]->(node)`.

> **See also.** SPARQL borrows its notation from 🟪 Turtle. The companion
> tutorial [Declarative Query Languages](https://database-tutorial.molnar.ai)
> teaches all three query languages in depth.

## 1.5 🟪 Data core

**What for.** A data format writes facts down so that another program, perhaps
in another language, can read them back unchanged.

**A small valid text.** One student in JSON:

```json
{
  "name": "Hana Sato",
  "program": "Computer Science",
  "start_year": 2023,
  "courses": ["CS101", "CS201", "CS301"]
}
```

Braces hold named values, brackets hold a list. There are no instructions: the
text does nothing, it only *is*.

**Who reads it.** A small parser inside some other program. It turns the text
into the objects of that program's language, or rejects it.

The other formats serve the same purpose with other priorities:

```yaml
name: Hana Sato
program: Computer Science
start_year: 2023
courses: [CS101, CS201, CS301]
```
```toml
name = "Hana Sato"
program = "Computer Science"
start_year = 2023
courses = ["CS101", "CS201", "CS301"]
```
```csv
name,program,start_year
Hana Sato,Computer Science,2023
```
```turtle
@prefix : <http://example.org/uni#> .
:s8 :name "Hana Sato" ;
    :program "Computer Science" ;
    :startYear 2023 .
```

YAML and TOML are popular for configuration files that people edit. CSV holds
one table, and so has no place for the list of courses. Turtle writes RDF
statements, each with a subject, a predicate and an object.

> **See also.** JSON grew out of 🟦 JavaScript, and Turtle data is queried with
> 🟧 SPARQL. The name YAML stands for "YAML Ain't Markup Language", and it is
> right.

## 1.6 ⚖️ Similarities and differences

| Question | 🟦 Programs | 🟩 Markup | 🟧 Query | 🟪 Data |
|----------|------------|----------|---------|--------|
| What does the text express? | A computation | A document | A question | Facts |
| Lead example here | Python | HTML | SQL | JSON |
| Style | Mostly imperative | Declarative | Declarative | Declarative |
| Who reads it? | Interpreter or compiler | Browser, converter, typesetter | Database server | Parser inside a program |
| Can it repeat and decide? | Yes | No | Partly, inside the database | No |
| Result | Output, any effect | A rendered page | A table of results | Data in memory |

What they share matters more: every one of them has tokens, a grammar and a
parser, and every parser is strict.

The borders are drawn by purpose, not by nature. LaTeX can in fact compute, and
SQL has recursion. People rarely choose them for that.

## 1.7 Common errors and debugging

- 🟦 **Expecting the computer to guess.** `prnt("Hello")` is one letter away from
  correct, and still means nothing.
- 🟩 **Expecting an error message.** Browsers repair broken HTML silently, each
  mistake in its own way. The page appears, but perhaps not as intended.
- 🟧 **Reading a query as a sequence of steps.** `SELECT` is written first, but the
  database evaluates `FROM` and `WHERE` before it.
- 🟪 **Confusing the format with the object.** JSON is a *text*. A Python
  dictionary that looks like it is not JSON until it is written out as text.

The most useful first question about any failure: did the parser reject the
text (syntax), or did it accept the text and something else went wrong?

## 1.8 Practice exercises

- **E1.1** For the grammar of course codes in 1.1, decide which are valid: `STAT310`,
  `BIO101`, `CS0001`, `ZZ000`.
- **E1.2** Extend that grammar so that a code may end in one capital letter, as in
  `CS301L` for a lab.
- 🟦 **E1.3** Change the Python program of 1.2 so that an average of 3.9 or more prints
  `high honors`.
- 🟩 **E1.4** Add a second paragraph to the HTML page that names the department.
- 🟧 **E1.5** Change the SQL query so that it lists the grades of `MATH101` instead.
- 🟪 **E1.6** Write yourself as a JSON object with a name, a program and a list of two
  courses.

Solutions are in [appendix A](10-solutions.md#chapter-1).

## 1.9 Advanced (optional)

### Grammars in practice

Real language definitions use the notation of 1.1, called **BNF**
(Backus-Naur form) or its extended variant EBNF. Tokens are usually described
by **regular expressions**. The pattern `([A-Z]{2}|[A-Z]{4})[0-9]{3}` says the
same as the whole course-code grammar.

Regular expressions cannot describe nesting of any depth, such as brackets in
brackets. That is why a grammar has two levels: regular expressions for tokens,
BNF for structure.

### 🟦 See the tree of a program

Python shows its own syntax tree:

```python
import ast
print(ast.dump(ast.parse("grade >= 3.7", mode="eval"), indent=2))
```
```output
Expression(
  body=Compare(
    left=Name(id='grade', ctx=Load()),
    ops=[
      GtE()],
    comparators=[
      Constant(value=3.7)]))
```

### 🟩 See the tree of a document

Every browser has developer tools (F12 or right-click, *Inspect*). The panel
*Elements* shows the tree after the browser has repaired the text. Compare it
with *View source*, which shows the text itself.

### 🟧 See the plan of a query

`EXPLAIN` returns the plan instead of the answer. It proves that the steps are
chosen by the database:

```sql
EXPLAIN (COSTS OFF)
SELECT name FROM student WHERE student_id = 8;
```
```output
         QUERY PLAN
----------------------------
 Seq Scan on student
   Filter: (student_id = 8)
(2 rows)
```

### 🟪 See the tree of a data file

A parsed JSON text is a tree as well: the object is the root, its values are
the branches, and strings, numbers, `true`, `false` and `null` are the leaves.
[Chapter 5](05-structure-and-nesting.md) follows this idea through all four
categories.

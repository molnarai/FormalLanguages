---
title: "5. Structure and nesting"
description: "Blocks, trees, tables and graphs: how languages put small parts together to large ones."
weight: 5
---

# 5. Structure and nesting

> **Reading paths.** Read 5.1 first, then any of sections 5.2 to 5.5. Web
> developer: 🟩 🟦 🟪. Data analyst: 🟧 🟪. Full survey: all four.

## 5.1 Concepts

Formal languages build large things out of small ones. A page contains a list,
the list contains items, an item contains a link. Placing a thing inside
another thing of the same kind is called **nesting**.

### Three shapes

| Shape | Idea | Good for |
|-------|------|----------|
| **Tree** | Every part is inside exactly one larger part | Documents, programs, JSON objects |
| **Table** | Rows with the same columns | Many things of one kind |
| **Graph** | Things with links between them, in any direction | Networks, relationships |

The same facts fit all three. Kavya Rao teaches CS301 and CS450.

As a tree:

```mermaid
flowchart TD
  K["instructor<br>Kavya Rao"] --> C["courses"]
  C --> A["CS301<br>Databases"]
  C --> B["CS450<br>Knowledge Graphs"]
```

As a table:

| course_id | title | instructor |
|-----------|-------|------------|
| CS301 | Databases | Kavya Rao |
| CS450 | Knowledge Graphs | Kavya Rao |

As a graph:

```mermaid
flowchart LR
  K(("Kavya Rao")) -- teaches --> A(("CS301"))
  K -- teaches --> B(("CS450"))
  B -- requires --> A
```

The tree shows the name once and has a top. The table repeats the name and is
easy to sort and count. The graph can also hold the link between the two
courses, for which the tree has no place.

### Matching pairs

Nesting works because every beginning has an end. A parser keeps a stack of
open parts, and a closing symbol must match the part opened last. That is the
whole reason for the rule "close in reverse order".

### Questions for the core sections

1. How is one part placed inside another?
2. How does a part end?
3. How do I reach an inner part from outside?

## 5.2 🟦 Programs core

Programs nest *statements* in blocks, and *values* in collections.

**Blocks.** A loop inside a function, a condition inside the loop:

```python
def honors(students):
    names = []
    for s in students:
        if s["average"] >= 3.5:
            names.append(s["name"])
    return names

print(honors([{"name": "Hana", "average": 3.53},
              {"name": "Ben", "average": 2.83}]))
```
```output
['Hana']
```

| Language | A block begins with | and ends with |
|----------|---------------------|---------------|
| Python | `:` and deeper indentation | the return to the former indentation |
| Java, JavaScript | `{` | `}` |
| Julia | `for`, `if`, `function` | `end` |
| Bash | `do`, `then`, `{` | `done`, `fi`, `}` |
| Prolog | `:-` after the head of a rule | `.` |

**Position decides the meaning.** Moving one line of the function by four
spaces keeps it valid and makes it wrong:

```python
def honors(students):
    names = []
    for s in students:
        if s["average"] >= 3.5:
            names.append(s["name"])
        return names

print(honors([{"name": "Ben", "average": 2.83},
              {"name": "Hana", "average": 3.53}]))
```
```output
[]
```

`return` is now inside the loop and ends the function after the first student.

**Values.** Lists and dictionaries nest freely. Each step inward is one pair of
brackets:

```python
instructor = {
    "name": "Kavya Rao",
    "courses": [
        {"id": "CS301", "title": "Databases"},
        {"id": "CS450", "title": "Knowledge Graphs"},
    ],
}
print(instructor["courses"][1]["title"])
```
```output
Knowledge Graphs
```
```javascript
const instructor = {
  name: "Kavya Rao",
  courses: [
    { id: "CS301", title: "Databases" },
    { id: "CS450", title: "Knowledge Graphs" },
  ],
};
console.log(instructor.courses[1].title);
```
```output
Knowledge Graphs
```
```julia
instructor = (
    name = "Kavya Rao",
    courses = [
        (id = "CS301", title = "Databases"),
        (id = "CS450", title = "Knowledge Graphs"),
    ],
)
println(instructor.courses[2].title)
```
```output
Knowledge Graphs
```

Read `instructor["courses"][1]["title"]` from left to right: the courses, of
these number 1, of this the title. Python and JavaScript count from 0, Julia
from 1.

## 5.3 🟩 Markup core

A document is a tree of elements. In the browser this tree is called the
**DOM** (document object model).

```html
<table>
  <caption>Courses of Kavya Rao</caption>
  <thead>
    <tr><th>Course</th><th>Title</th></tr>
  </thead>
  <tbody>
    <tr><td>CS301</td><td>Databases</td></tr>
    <tr><td>CS450</td><td>Knowledge Graphs</td></tr>
  </tbody>
</table>
```

| Language | A part begins with | and ends with |
|----------|--------------------|---------------|
| HTML | `<ul>` | `</ul>`; some elements, such as `<br>`, have no end tag |
| Markdown | `- `, `> `, indentation | a blank line, or less indentation |
| XML | `<course>` | `</course>`, or `<course/>` for an empty element |
| LaTeX | `\begin{itemize}`, `{` | `\end{itemize}`, `}` |

**Some nestings are forbidden.** HTML has rules about what may be inside what.
A paragraph cannot contain a list. The parser closes the paragraph on its own,
and the later `</p>` belongs to nothing:

```html
<p>Courses:
  <ul>
    <li>CS301</li>
  </ul>
</p>
```
```error
line 5 column 1 - Warning: inserting implicit <p>
line 5 column 1 - Warning: trimming empty <p>
```

The checker says it in its own way: it met `</p>` without an open paragraph,
inserted an empty one, and dropped it again.

**Nested lists** in two notations:

```markdown
- Kavya Rao
  - CS301
  - CS450
- Liam Byrne
```
```output
<ul>
<li>Kavya Rao
<ul>
<li>CS301</li>
<li>CS450</li>
</ul>
</li>
<li>Liam Byrne</li>
</ul>
```
```latex
\begin{itemize}
  \item Kavya Rao
  \begin{itemize}
    \item CS301
    \item CS450
  \end{itemize}
  \item Liam Byrne
\end{itemize}
```

In Markdown, two spaces of indentation are the entire difference between a
course and a new instructor.

**Reaching an inner part.** Style sheets and scripts use *selectors* for HTML:
`table tbody td` means every `td` inside a `tbody` inside a `table`. XML has the
path language XPath:

```console
$ echo '<uni><course id="CS301"><title>Databases</title></course></uni>' > uni.xml
$ xmllint --xpath '/uni/course[@id="CS301"]/title/text()' uni.xml
Databases
```

## 5.4 🟧 Query core

Queries work on a structure and return one. For SQL both are tables; for SPARQL
and Cypher the data is a graph and the result is a table.

**Links in tables.** A table has no nesting. The course row contains the number
of its instructor, and a `JOIN` follows that number:

```sql
SELECT i.name, c.course_id, c.title
FROM instructor i
JOIN course c ON c.instructor_id = i.instructor_id
WHERE i.name = 'Kavya Rao'
ORDER BY c.course_id;
```
```output
   name    | course_id |      title
-----------+-----------+------------------
 Kavya Rao | CS301     | Databases
 Kavya Rao | CS340     | Machine Learning
 Kavya Rao | CS450     | Knowledge Graphs
(3 rows)
```

**Links in graphs.** The link is part of the data, and the query draws it:

```sparql
PREFIX : <http://example.org/uni#>
SELECT ?title ?needs
WHERE {
  ?c :taughtBy ?i ; :title ?title ;
     :requires ?r .
  ?i :name "Kavya Rao" .
  ?r :title ?needs .
}
ORDER BY ?title ?needs
```
```output
title            | needs
-----------------+---------------------------
Databases        | Data Structures
Knowledge Graphs | Databases
Machine Learning | Data Structures
Machine Learning | Linear Algebra
Machine Learning | Probability and Statistics
```
```cypher
MATCH (:Instructor {name: 'Kavya Rao'})
      -[:TEACHES]->(c:Course)
      -[:REQUIRES]->(r:Course)
RETURN c.title AS title, r.title AS needs
ORDER BY title, needs
```
```output
title            | needs
-----------------+---------------------------
Databases        | Data Structures
Knowledge Graphs | Databases
Machine Learning | Data Structures
Machine Learning | Linear Algebra
Machine Learning | Probability and Statistics
```

**Nested queries.** A query in parentheses can stand where a value or a table is
expected. This one finds the courses with more credits than the average:

```sql
SELECT course_id, credits
FROM course
WHERE credits > (SELECT avg(credits) FROM course)
ORDER BY course_id;
```
```output
 course_id | credits
-----------+---------
 CS101     |       4
 CS201     |       4
 MATH101   |       4
(3 rows)
```

The inner query is complete on its own. Run it alone first, and you know what
the outer one compares with.

**Named steps.** Deep nesting is hard to read. `WITH` gives an inner query a
name and puts it first:

```sql
WITH average AS (
    SELECT student_id, avg(grade) AS gpa
    FROM enrollment
    GROUP BY student_id
)
SELECT s.name, round(a.gpa, 2) AS gpa
FROM average a
JOIN student s ON s.student_id = a.student_id
WHERE a.gpa >= 3.5
ORDER BY a.gpa DESC;
```
```output
     name     | gpa
--------------+------
 Chen Li      | 3.85
 Farah Haddad | 3.75
 Amara Osei   | 3.68
 Hana Sato    | 3.53
(4 rows)
```

## 5.5 🟪 Data core

| Language | Shape | Nesting |
|----------|-------|---------|
| JSON | tree | `{ }` and `[ ]` |
| YAML | tree | indentation |
| TOML | tree | `[section]`, `[[list of sections]]` |
| CSV | table | none |
| Turtle | graph | links by name |

One instructor with two courses, as a tree in three notations:

```json
{
  "name": "Kavya Rao",
  "courses": [
    {"id": "CS301", "title": "Databases"},
    {"id": "CS450", "title": "Knowledge Graphs"}
  ]
}
```
```yaml
name: Kavya Rao
courses:
  - id: CS301
    title: Databases
  - id: CS450
    title: Knowledge Graphs
```
```toml
name = "Kavya Rao"

[[courses]]
id = "CS301"
title = "Databases"

[[courses]]
id = "CS450"
title = "Knowledge Graphs"
```

All three give the same data. In YAML, the dash starts a new list item and the
keys below it must line up.

**A table is flat.** CSV cannot put courses inside an instructor. The usual way
out is one row per course, with the name repeated:

```csv
instructor,course_id,title
Kavya Rao,CS301,Databases
Kavya Rao,CS450,Knowledge Graphs
```
```output
[
  {"instructor": "Kavya Rao", "course_id": "CS301", "title": "Databases"},
  {"instructor": "Kavya Rao", "course_id": "CS450", "title": "Knowledge Graphs"}
]
```

**A graph has no top.** Turtle lists statements, and the names connect them.
The order of the statements is irrelevant:

```turtle
@prefix : <http://example.org/uni#> .
:i3    :name "Kavya Rao" .
:CS301 :title "Databases" ; :taughtBy :i3 .
:CS450 :title "Knowledge Graphs" ;
       :taughtBy :i3 ; :requires :CS301 .
```
```output
6 triples
```

**Reaching an inner part.** The command-line tool `jq` has a path notation for
JSON:

```console
$ echo '{"name": "Kavya Rao", "courses": [{"id": "CS301"}, {"id": "CS450"}]}' > rao.json
$ jq '.courses[1].id' rao.json
"CS450"
```

## 5.6 ⚖️ Similarities and differences

| Question | 🟦 Programs | 🟩 Markup | 🟧 Query | 🟪 Data |
|----------|------------|----------|---------|--------|
| Shape | tree of blocks | tree of elements | tables, or a graph | tree, table or graph |
| Beginning and end | braces, `end`, indentation | tags, environments | clause keywords, parentheses | braces, indentation, headers |
| Path to an inner part | `a["b"][0]` | selector, XPath | join, or a pattern | `jq` path, key by key |
| Limit of depth | readability | content rules of HTML | readability | none, except CSV |

Changing the shape is a common source of work. A tree becomes a table by
repeating the outer values, as in the CSV example. A table becomes a tree by
grouping. A graph fits into neither without a decision about which links to
keep.

## 5.7 Common errors and debugging

- **Lost in brackets.** Let the editor help: place the cursor on a bracket, and
  most editors highlight its partner. A formatter makes the structure visible.
- 🟦 **A result too early or too often.** Check the indentation of `return` and
  `print`: inside or outside the loop?
- 🟩 **Layout broken below one point.** An element was not closed. Run a validator
  rather than searching by eye.
- 🟧 **Too many rows.** A join without the right condition pairs every row with
  every other.
- 🟪 **`KeyError` or `undefined` in the reading program.** The path is wrong by one
  level. Print the outer object first, then go in step by step.

## 5.8 Practice exercises

- **E5.1** Draw your own study program as a tree: program, years, courses.
- 🟦 **E5.2** Print the *id* of the first course in the nested Python value of 5.2.
- 🟦 **E5.3** In the wrong version of `honors`, what is printed if Hana comes first?
- 🟩 **E5.4** Write a nested HTML list with two departments and two courses in each.
- 🟧 **E5.5** Write an SQL query for the names of students enrolled in a course of
  Jonas Weber, without duplicates.
- 🟪 **E5.6** Turn this YAML into JSON: `dept: CS` followed by a list `courses` with the
  items `CS101` and `CS201`.

Solutions are in [appendix A](10-solutions.md#chapter-5).

## 5.9 Advanced (optional)

### 🟦 Recursion follows nesting

A function that calls itself can walk through a tree of any depth:

```python
needs = {"CS450": ["CS301"], "CS301": ["CS201"], "CS201": ["CS101"]}

def show(course, depth=0):
    print("  " * depth + course)
    for c in needs.get(course, []):
        show(c, depth + 1)

show("CS450")
```
```output
CS450
  CS301
    CS201
      CS101
```

In Prolog this is the natural style. A rule may refer to itself:

```prolog
requires(cs450, cs301).
requires(cs301, cs201).
requires(cs201, cs101).

before(X, Y) :- requires(X, Y).
before(X, Z) :- requires(X, Y), before(Y, Z).

:- forall(before(cs450, C), writeln(C)).
```
```output
cs301
cs201
cs101
```

### 🟩 One tree, several views

The browser combines the DOM with the style sheet to a second tree of visible
boxes, and with accessibility rules to a third one for screen readers. Correct
nesting matters even where it is invisible.

### 🟧 Paths of any length

Graph languages have a notation for "one or more steps". `+` stands for it in
both:

```sparql
PREFIX : <http://example.org/uni#>
SELECT ?title
WHERE { :CS450 :requires+ ?c . ?c :title ?title }
ORDER BY ?title
```
```output
title
---------------------------
Data Structures
Databases
Introduction to Programming
```
```cypher
MATCH (:Course {id: 'CS450'})
      -[:REQUIRES]->+(c:Course)
RETURN DISTINCT c.title AS title
ORDER BY title
```
```output
title
---------------------------
Data Structures
Databases
Introduction to Programming
```

SQL needs a recursive query, `WITH RECURSIVE`, for the same question.

### 🟪 References inside a tree

YAML can name a part with `&` and repeat it with `*`. That turns the tree into
a small graph:

```yaml
rao: &rao {name: Kavya Rao, dept: CS}
CS301: {title: Databases, instructor: *rao}
CS450: {title: Knowledge Graphs, instructor: *rao}
```
```output
{
  "rao": {"name": "Kavya Rao", "dept": "CS"},
  "CS301": {"title": "Databases", "instructor": {"name": "Kavya Rao", "dept": "CS"}},
  "CS450": {"title": "Knowledge Graphs", "instructor": {"name": "Kavya Rao", "dept": "CS"}}
}
```

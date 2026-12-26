---
title: "4. Values and data types"
description: "Text, numbers, truth values, missing values and dates, and what happens to them on the way from one language to another."
weight: 4
---

# 4. Values and data types

> **Reading paths.** Read 4.1 first, then any of sections 4.2 to 4.5. Web
> developer: 🟩 🟦 🟪. Data analyst: 🟧 🟪. Full survey: all four.

## 4.1 Concepts

`301` and `"301"` look alike and are different. The first is a number, and you
can add one to it. The second is a text of three characters. The **data type**
of a value decides what can be done with it.

| Type | Typical values | Typical question |
|------|----------------|------------------|
| **String** (text) | `"Hana Sato"`, `"CS301"` | How long is it? |
| **Integer** (whole number) | `3`, `-12` | What is the sum? |
| **Decimal or floating point** | `3.7`, `4.0` | What is the average? |
| **Boolean** | true, false | Is the condition met? |
| **Missing value** | `null`, `None`, `NULL` | Is there a value at all? |
| **Date and time** | `2026-01-15` | How many days until then? |

### Quotes decide

In most languages, quotes make the difference between text and everything else:

- `3.7` is a number, `"3.7"` is a text.
- `true` is a truth value, `"true"` is a text.
- `average` is a name, `"average"` is a text.

Some values look like numbers and are none. Phone numbers, postal codes and
student numbers with leading zeros are texts: nobody adds them up, and `00123`
must not become `123`.

### Missing is not zero

A missing grade is not `0`, not an empty text and not false. It means "there is
no value here". Most languages have a special symbol for it.

### Dates

Write dates as `2026-01-15`: year, month, day. This format is the standard ISO
8601. It has only one reading, unlike `01/02/2026`, and it sorts correctly even
as text.

### Questions for the core sections

1. How do I write text, numbers and truth values?
2. How do I write a missing value?
3. What happens when types are mixed?

## 4.2 🟦 Programs core

| Language | Text | Number | Truth | Missing |
|----------|------|--------|-------|---------|
| Python | `"a"` or `'a'` | `3`, `3.7` | `True`, `False` | `None` |
| Java | `"a"` | `3`, `3.7` | `true`, `false` | `null` |
| JavaScript | `"a"`, `'a'` or `` `a` `` | `3`, `3.7` | `true`, `false` | `null`, `undefined` |
| Bash | `a`, `"a"`, `'a'` | everything is text | exit status of a command | empty text |
| Julia | `"a"` | `3`, `3.7` | `true`, `false` | `missing`, `nothing` |
| Prolog | `"a"`, atoms `a`, `'A b'` | `3`, `3.7` | success or failure of a goal | no fact |

Python shows the type of any value:

```python
for value in ["CS301", 3, 3.7, True, None]:
    print(repr(value), type(value).__name__)
```
```output
'CS301' str
3 int
3.7 float
True bool
None NoneType
```

### Mixing types

What is the text `"3"` plus the number `4`? The languages disagree:

```python
print("3" + 4)
```
```error
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print("3" + 4)
          ~~~~^~~
TypeError: can only concatenate str (not "int") to str
```
```javascript
console.log("3" + 4);
console.log("3" * 4);
```
```output
34
12
```
```julia
println("3" + 4)
```
```error
ERROR: LoadError: MethodError: no method matching +(::String, ::Int64)
The function `+` exists, but no method is defined for this combination of argument types.

Closest candidates are:
  +(::Any, ::Any, !Matched::Any, !Matched::Any...)
  +(!Matched::Complex{Bool}, ::Real)
  +(!Matched::Missing, ::Number)
  ...

in expression starting at main.jl:1
```

Python and Julia refuse. JavaScript converts silently, once in each direction:
`+` glues texts, `*` multiplies numbers. Convert explicitly, and the question
does not arise:

```python
print(int("3") + 4)
print("3" + str(4))
```
```output
7
34
```

### When types are checked

In Java, every variable has a declared type. The compiler finds the mistake
before the program runs. This is called **static typing**; Python, JavaScript
and Julia check at run time, which is **dynamic typing**.

```java
public class Main {
    public static void main(String[] args) {
        int credits = "three";
        System.out.println(credits);
    }
}
```
```error
Main.java:3: error: incompatible types: String cannot be converted to int
        int credits = "three";
                      ^
1 error
error: compilation failed
```

### Decimal numbers are approximations

```python
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(round(0.1 + 0.2, 2) == 0.3)
```
```output
0.30000000000000004
False
True
```

Floating-point numbers are stored in binary, and `0.1` has no exact binary
form. This is the same in nearly all languages. Compare rounded values, and use
a decimal type for money.

## 4.3 🟩 Markup core

In markup, almost everything is text. The number in `<td>3.7</td>` is two
digits and a dot. Only a program that reads the page can turn it into a number.

| Language | Text | Number, truth, date | Missing |
|----------|------|---------------------|---------|
| HTML | between tags; attributes in quotes | text, some attributes have rules | an absent element or attribute |
| Markdown | everything | text | nothing |
| XML | between tags; attributes in quotes | text, unless a schema defines types | an absent or empty element |
| LaTeX | everything | text, except lengths and counters | an empty argument |

**Typed attributes in HTML.** A few attributes accept only certain values:

```html
<label>Credits: <input type="number" min="1" max="6" value="3"></label>
<label>Start: <input type="date" value="2026-01-15"></label>
<label><input type="checkbox" checked> enrolled</label>
```

`checked` is a **boolean attribute**. Its presence means true and its absence
means false. `checked="false"` also means *true*, because the attribute is
there.

**Meaning for machines.** `<time>` shows one text to people and gives another
to programs:

```html
<p>Classes begin on <time datetime="2026-01-15">January 15</time>.</p>
```

**Missing or empty in XML.** These two students differ. The first has no known
email element, the second has an empty one:

```xml
<students>
  <student><name>Chen Li</name></student>
  <student><name>Farah Haddad</name><email></email></student>
</students>
```

XML itself attaches no meaning to the difference. The people who exchange the
file must agree on one.

## 4.4 🟧 Query core

| Language | Text | Number | Truth | Missing |
|----------|------|--------|-------|---------|
| SQL | `'a'` | `3`, `3.7` | `TRUE`, `FALSE` | `NULL` |
| SPARQL | `"a"`, `"a"@en` | `3`, `3.7` | `true`, `false` | no triple; variable *unbound* |
| Cypher | `'a'` or `"a"` | `3`, `3.7` | `true`, `false` | `null` |

In a relational database the type belongs to the *column*. Every value in it
has that type, and the database rejects anything else:

```sql
INSERT INTO course (course_id, title, credits, dept)
VALUES ('CS360', 'Compilers', 'three', 'CS');
```
```error
ERROR:  invalid input syntax for type integer: "three"
LINE 2: VALUES ('CS360', 'Compilers', 'three', 'CS');
                                      ^
```

Graph databases attach the type to each single value, so the same property may
be a number here and a text there. That is flexible, and it is your task to
prevent it.

### NULL is a third answer

Is an unknown grade greater than 3? Neither yes nor no. SQL and Cypher answer
`NULL`, and `WHERE` keeps only rows where the answer is true:

```sql
SELECT count(*)                               AS students,
       count(*) FILTER (WHERE email = NULL)   AS wrong_test,
       count(*) FILTER (WHERE email IS NULL)  AS without_email
FROM student;
```
```output
 students | wrong_test | without_email
----------+------------+---------------
        8 |          0 |             2
(1 row)
```
```cypher
MATCH (s:Student)
WHERE s.email IS NULL
RETURN s.name AS name ORDER BY name
```
```output
name
------------
Chen Li
Farah Haddad
```
```sparql
PREFIX : <http://example.org/uni#>
SELECT ?name
WHERE {
  ?s a :Student ; :name ?name .
  FILTER NOT EXISTS { ?s :email ?mail }
}
ORDER BY ?name
```
```output
name
------------
Chen Li
Farah Haddad
```

Always write `IS NULL`, never `= NULL`. RDF has no null at all: the triple is
simply not there, and SPARQL asks for its absence.

### Dates are a type

```sql
SELECT DATE '2026-05-01' - DATE '2026-01-15' AS days,
       DATE '2026-01-15' + 7                 AS a_week_later;
```
```output
 days | a_week_later
------+--------------
  106 | 2026-01-22
(1 row)
```

With texts in place of dates, neither calculation would work.

## 4.5 🟪 Data core

| Language | Text | Number | Truth | Missing | Date |
|----------|------|--------|-------|---------|------|
| JSON | `"a"` | `3`, `3.7` | `true`, `false` | `null` | text by agreement |
| YAML | `a`, `"a"`, `'a'` | `3`, `3.7` | `true`, `false` | `null`, `~` or nothing | `2026-01-15` |
| TOML | `"a"`, `'a'` | `3`, `3.7` | `true`, `false` | leave the key out | `2026-01-15` |
| CSV | everything | text | text | empty field, by agreement | text |
| Turtle | `"a"` | `3`, `3.7` | `true`, `false` | leave the statement out | `"2026-01-15"^^xsd:date` |

### JSON has six types

String, number, boolean, null, array and object. There is no date and no
comment. Dates are written as texts, preferably in ISO form:

```json
{"id": "CS301", "credits": 3, "open": true, "room": null, "starts": "2026-01-15"}
```
```output
{
  "id": "CS301",
  "credits": 3,
  "open": true,
  "room": null,
  "starts": "2026-01-15"
}
```

### CSV has one

Every field is text. The reading program must know or guess the types:

```csv
student_no,name,grade
00123,Hana Sato,4.0
00124,Chen Li,
```
```output
[
  {"student_no": "00123", "name": "Hana Sato", "grade": "4.0"},
  {"student_no": "00124", "name": "Chen Li", "grade": ""}
]
```

A spreadsheet that opens this file shows `123`, because it guesses "number".
The zeros are lost as soon as somebody saves the file. The empty grade may mean
"missing" or "empty text", and the file cannot say which.

### YAML guesses for you

Text needs no quotes in YAML, so the parser decides by the look of a value:

```yaml
version: 1.10
course: CS301
country: no
room: "101"
```
```output
{"version": 1.1, "course": "CS301", "country": false, "room": "101"}
```

`1.10` became the number `1.1`, and `no` became *false*. The second case is
known as the Norway problem, after the country code NO. It affects parsers for
YAML 1.1, like the popular one used here. In YAML 1.2 only `true` and `false`
are booleans. The remedy is the same for both: put quotes around text that
could be mistaken for something else.

### Turtle names its types

A type can be attached to any value with `^^`, and a language with `@`:

```turtle
@prefix : <http://example.org/uni#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:CS301 :credits 3 ;
       :starts "2026-01-15"^^xsd:date ;
       :title "Databases"@en , "Datenbanken"@de .
```
```output
4 triples
```

## 4.6 ⚖️ Similarities and differences

| Question | 🟦 Programs | 🟩 Markup | 🟧 Query | 🟪 Data |
|----------|------------|----------|---------|--------|
| Main type | many, extensible | text | defined per column or value | five to ten basic types |
| Who sets the type? | the declaration or the value | the reader of the document | the table, or the value | quotes and notation |
| Missing | `None`, `null` | absent element | `NULL` or absence | `null`, absence, empty field |
| Types mixed | error or silent conversion | does not happen | error, few conversions | does not happen |
| Date | a library type | text | a type | text, or a type in YAML and TOML |

### From one language to another

Data changes its notation at every border. The table shows JSON and SQL, and
the matching Python values between them:

| Meaning | JSON | Python | SQL |
|---------|------|--------|-----|
| Text | `"CS301"` | `"CS301"` | `'CS301'` |
| Whole number | `3` | `3` | `3` (`integer`) |
| Decimal number | `3.7` | `3.7` | `3.7` (`numeric`) |
| Truth | `true` | `True` | `TRUE` |
| Missing | `null` | `None` | `NULL` |
| Date | `"2026-01-15"` | `date(2026, 1, 15)` | `DATE '2026-01-15'` |
| List | `[1, 2]` | `[1, 2]` | usually a second table |

JSON has only one number type. Whether `3` and `3.0` are the same is decided by
the reading program.

## 4.7 Common errors and debugging

- **Leading zeros vanish.** The value was treated as a number somewhere. Store it
  as text at the source.
- **`"10"` sorts before `"9"`.** The values are texts and are compared letter by
  letter.
- 🟦 **`TypeError`.** Print the value *and* its type. Input from files, forms and
  the keyboard is text.
- 🟩 **`checked="false"` is checked.** Remove the attribute instead.
- 🟧 **Rows are missing from the result.** A condition on a column with `NULL` is
  neither true nor false.
- 🟪 **A number arrives as text.** Look for quotes in the file: `"credits": "3"`.

## 4.8 Practice exercises

- **E4.1** Which type fits each value: a postal code, a number of credits, a phone
  number, a birthday, the answer to "is enrolled"?
- 🟦 **E4.2** Predict the results in Python: `"4" * 3`, `4 * 3`, `int("4") * 3`.
- 🟩 **E4.3** Write a checkbox in HTML that is not checked.
- 🟧 **E4.4** Write an SQL query for all enrollments without a grade.
- 🟪 **E4.5** Correct this YAML so that all three values are texts:
  `{answer: yes, zip: 01234, version: 3.10}`.
- 🟪 **E4.6** Write the CSV rows of 4.5 as a JSON list. Decide what to do with the empty
  grade.

Solutions are in [appendix A](10-solutions.md#chapter-4).

## 4.9 Advanced (optional)

### 🟦 Type hints

Python lets you note the expected types. They are not checked at run time, but
editors and tools such as `mypy` use them:

```python
def average(grades: list[float]) -> float:
    return sum(grades) / len(grades)

print(average([3.3, 3.3, 4.0]))
```
```output
3.533333333333333
```

The last digits show again that floating-point numbers are approximations.

### 🟩 Types for XML

A schema language (XML Schema or RELAX NG) defines which elements a document
may have and which type each of them has. A validator then rejects
`<credits>three</credits>`, although the text is well-formed XML.

### 🟧 Exact and approximate numbers

```sql
SELECT 0.1 + 0.2 = 0.3                 AS exact_numeric,
       0.1::float8 + 0.2::float8 = 0.3 AS binary_float;
```
```output
 exact_numeric | binary_float
---------------+--------------
 t             | f
(1 row)
```

SQL numbers with a decimal point have the exact type `numeric`. The type
`float8` behaves like a Python float.

### 🟪 Types for JSON

JSON Schema is a language for describing JSON documents, and it is itself
written in JSON:

```json
{
  "type": "object",
  "required": ["id", "credits"],
  "properties": {
    "id": {"type": "string", "pattern": "^[A-Z]{2,4}[0-9]{3}$"},
    "credits": {"type": "integer", "minimum": 1, "maximum": 6}
  }
}
```

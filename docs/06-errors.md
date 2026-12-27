---
title: "6. Reading and writing errors"
description: "Four kinds of errors, how to read a message, and how to narrow down a problem when there is no message."
weight: 6
---

# 6. Reading and writing errors

> **Reading paths.** Read 6.1 first, then any of sections 6.2 to 6.5. Web
> developer: 🟩 🟦 🟪. Data analyst: 🟧 🟪. Full survey: all four.

## 6.1 Concepts

Everybody who writes in formal languages makes errors all day. Experienced
people do not make fewer of them. They read the messages, and they find the
place faster.

### Four kinds of errors

| Kind | What happened | When you notice |
|------|---------------|-----------------|
| **Syntax error** | The text breaks the grammar | Before anything runs |
| **Semantic error** | The grammar is fine, but the text refers to something impossible | When the meaning is checked |
| **Runtime error** | The work began and could not be finished | During execution, perhaps only with some input |
| **Logic error** | Everything ran and the result is wrong | When somebody looks at the result |

The later an error shows, the more expensive it is. A logic error gives no
message at all.

A single space or line break can cause errors of any kind. They are hard to
find, because nothing seems to be there. The core sections show examples. What
whitespace is, and how to make it visible, stands in
[chapter 2](02-syntax-and-strictness.md#characters-you-cannot-see).

### How to read a message

Nearly every message answers three questions:

1. **Where?** A file, a line, often a column with a marker `^`.
2. **What?** The kind of error and a short reason.
3. **Which?** The name or symbol that caused it.

### How to search

1. **Read the first error first.** Later ones are often consequences.
2. **Look at the reported line, then at the lines before it.** The parser
   reports where it gave up, not where you slipped.
3. **Shrink the problem.** Remove half of the text. If the error stays, it is in
   the other half. Repeat until a few lines are left.
4. **Change one thing at a time** and run again.
5. **Search the message** without your own names in it. `is not defined` finds
   help, `averge is not defined` does not.

### Questions for the core sections

1. What does a syntax error look like, and what a semantic one?
2. What can still go wrong while the work is running?
3. How do I find a wrong result that causes no message?

## 6.2 🟦 Programs core

**Syntax error.** The closing parenthesis is missing:

```python
grades = [3.3, 3.3, 4.0]
average = (sum(grades) / len(grades)
print(average)
```
```error
  File "main.py", line 2
    average = (sum(grades) / len(grades)
              ^
SyntaxError: '(' was never closed
```

Nothing was executed, not even the first line.

**Semantic error.** Names and types do not fit. Java finds this when compiling:

```java
public class Main {
    public static void main(String[] args) {
        double average = 3.53;
        System.out.println(averge);
    }
}
```
```error
Main.java:4: error: cannot find symbol
        System.out.println(averge);
                           ^
  symbol:   variable averge
  location: class Main
1 error
error: compilation failed
```

Python looks a name up only when it reaches it. The same slip is a runtime
error there, and the lines before it have already done their work:

```python
average = 3.53
print("computing ...")
print(averge)
```
```error
computing ...
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(averge)
          ^^^^^^
NameError: name 'averge' is not defined. Did you mean: 'average'?
```

**Runtime error.** This function is correct for every student with a grade. For
a new student the list is empty:

```python
def average(grades):
    return sum(grades) / len(grades)

print(average([3.3, 4.0]))
print(average([]))
```
```error
3.65
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    print(average([]))
          ^^^^^^^^^^^
  File "main.py", line 2, in average
    return sum(grades) / len(grades)
           ~~~~~~~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

A Python *traceback* is read from the bottom. The last line says what happened.
Above it stand the calls that led there, the most recent one last.

**Logic error.** No message, a plausible number, and it is wrong:

```python
a, b = 3.0, 4.0
print("average:", a + b / 2)
```
```output
average: 5.0
```

Division comes before addition, so only `b` was halved. Such errors are found
by checking a case whose answer you know. An `assert` keeps the check in the
program:

```python
def average(a, b):
    return a + b / 2

assert average(3.0, 4.0) == 3.5, "average of 3 and 4 must be 3.5"
```
```error
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    assert average(3.0, 4.0) == 3.5, "average of 3 and 4 must be 3.5"
           ^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: average of 3 and 4 must be 3.5
```

Other languages report the same things in their own words:

```javascript
const student = { name: "Hana" };
console.log(student.advisor.name);
```
```error
main.js:2
console.log(student.advisor.name);
                            ^

TypeError: Cannot read properties of undefined (reading 'name')
```
```julia
grades = [3.3, 3.3, 4.0]
println(grades[4])
```
```error
ERROR: LoadError: BoundsError: attempt to access 3-element Vector{Float64} at index [4]
in expression starting at main.jl:2
```

### When whitespace is the error

**An extra space.** Whether a space is allowed depends on the language. Python
accepts one between the name of a function and the parenthesis, Julia does not:

```python
print ("hello")
```
```output
hello
```
```julia
println ("hello")
```
```error
ERROR: LoadError: ParseError:
# Error @ main.jl:1:8
println ("hello")
#      ╙ ── whitespace is not allowed here
in expression starting at main.jl:1
```

Even in Python, the usual style is `print("hello")`, without the space.

**A line break too early.** In Python, the end of the line normally ends the
statement. Here it ends before the value:

```python
x =
   -3
print(x)
```
```error
  File "main.py", line 1
    x =
       ^
SyntaxError: invalid syntax
```

Java, JavaScript and Julia accept this line break, because they see that the
statement is not complete. In Python, parentheses say the same: inside them,
line breaks and indentation are free.

```python
x = (
   -3
)
print(x)
```
```output
-3
```

**A line break without a message.** This is the dangerous case. The author
wanted to compute `5 - 3`:

```python
x = 5
- 3
print(x)
```
```output
5
```

Python reads two complete statements. The second computes `-3` and throws it
away. This is a logic error: no message, and a wrong result.

**Wrong indentation.** An indented second line does cause a message, because
nothing before it opened a block:

```python
x = 5
   - 3
print(x)
```
```error
  File "main.py", line 2
    - 3
IndentationError: unexpected indent
```

If the indentation looks right and Python still complains, tabs and spaces may
be mixed. [Chapter 2](02-syntax-and-strictness.md#whitespace-surprises) shows the
message, `TabError`.

## 6.3 🟩 Markup core

**Syntax error.** XML stops, HTML repairs, LaTeX stops and asks. A forgotten
end of an environment in LaTeX:

```latex
\begin{itemize}
  \item Databases
```
```error
! LaTeX Error: \begin{itemize} on input line 1 ended by \end{document}.

l.3 \end{document}
```

The message names both ends: what was opened and what was found instead.

**Semantic error.** The form is right, but a name does not exist or a rule about
its use is broken. HTML allows only defined attributes on an element:

```html
<p colour="red">Late registration ends today.</p>
```
```error
line 1 column 1 - Warning: <p> proprietary attribute "colour"
```

In LaTeX, a reference to a missing label is only a warning in the log, and the
document shows `??`:

```latex
See Section~\ref{sec:grades}.
```
```output
See Section ??.
```

**Runtime error.** A page that is displayed can still have broken parts: an
image that cannot be loaded, a link to a deleted page. The browser's developer
tools list them under *Console* and *Network*.

**Logic error.** Valid text with the wrong meaning. Here somebody wanted large
text and used a heading:

```html
<h1>Databases</h1>
<h1>Please bring your laptop.</h1>
```

No tool complains, but a table of contents or a screen reader now presents the
second line as a title.

**How to search.** Validate first. The page may *look* right and be wrong. For
HTML use the W3C validator at <https://validator.w3.org>, for XML `xmllint`.

## 6.4 🟧 Query core

**Syntax error.** A comma is left over:

```sql
SELECT name, program,
FROM student;
```
```error
ERROR:  syntax error at or near "FROM"
LINE 2: FROM student;
        ^
```

The comma promises another column. The parser finds `FROM`, which cannot be
one, and reports the place *after* the mistake.

**Semantic error.** The parser is satisfied, but the database does not know the
column:

```sql
SELECT name, adress FROM student;
```
```error
ERROR:  column "adress" does not exist
LINE 1: SELECT name, adress FROM student;
                     ^
```

A graph database has no fixed list of properties, so the same slip is not an
error. The value is missing, and nothing more happens:

```cypher
MATCH (s:Student {id: 8})
RETURN s.name AS name, s.adress AS adress
```
```output
name      | adress
----------+-------
Hana Sato |
```

**Runtime error.** The query is valid, and one row makes it fail:

```sql
SELECT course_id, 12 / (credits - 3) AS x
FROM course;
```
```error
ERROR:  division by zero
```

**Logic error.** Who studies Data Science and began in 2023 or 2024? The query
runs and returns too much:

```sql
SELECT name, program, start_year FROM student
WHERE start_year = 2024 OR start_year = 2023
  AND program = 'Data Science'
ORDER BY name;
```
```output
     name     |     program      | start_year
--------------+------------------+------------
 Amara Osei   | Data Science     |       2023
 Chen Li      | Data Science     |       2024
 Diego Ramos  | Statistics       |       2024
 Elif Kaya    | Computer Science |       2024
 Farah Haddad | Data Science     |       2023
(5 rows)
```

Diego and Elif do not study Data Science. `AND` binds more tightly than `OR`.
Parentheses say what is meant:

```sql
SELECT name, program, start_year FROM student
WHERE (start_year = 2024 OR start_year = 2023)
  AND program = 'Data Science'
ORDER BY name;
```
```output
     name     |   program    | start_year
--------------+--------------+------------
 Amara Osei   | Data Science |       2023
 Chen Li      | Data Science |       2024
 Farah Haddad | Data Science |       2023
(3 rows)
```

**How to search.** Build a query in steps. Begin with `FROM` and look at the
rows, then add one condition at a time and watch the number of rows.

## 6.5 🟪 Data core

**Syntax error.** A comma is missing between two entries:

```json
{
  "id": "CS301"
  "credits": 3
}
```
```error
Expecting ',' delimiter: line 3 column 3 (char 20)
```

The error is reported in line 3, where the parser wanted a comma. The place to
repair is the end of line 2.

In YAML, a missing *space* is enough. The colon must be followed by one:

```yaml
id:CS301
credits: 3
```
```error
mapping values are not allowed here
  in data.yaml, line 2, column 8:
    credits: 3
           ^
```

Again the reported line is correct, and the mistake is in the line before it.

A list that is never closed is reported at the end of the text:

```json
{"id": "CS301", "topics": ["SQL", "SPARQL"}
```
```error
Expecting ',' delimiter: line 1 column 43 (char 42)
```

**Semantic error.** The text is valid, but does not mean what the reading
program needs. A parser cannot find this:

```json
{"id": "CS301", "credits": "three"}
```

Such errors are found with a *schema*, a formal description of the expected
data. See [the advanced section of chapter 4](04-values-and-types.md#49-advanced-optional).

**Runtime error.** The program that uses the data fails, sometimes far away
from the file. Check the data right after reading it, so that the message
appears near the cause.

**Logic error.** The file is valid and says something wrong. In this YAML,
`credits` slipped one level to the left:

```yaml
course:
  id: CS301
credits: 3
```
```output
{"course": {"id": "CS301"}, "credits": 3}
```

The parsed form shows it at once: `credits` is not inside `course`.

**How to search.** Look at what the parser understood rather than at the file.
Format it, count the rows or records, and look at the first and the last one.

## 6.6 ⚖️ Similarities and differences

| Kind of error | 🟦 Programs | 🟩 Markup | 🟧 Query | 🟪 Data |
|---------------|------------|----------|---------|--------|
| Syntax | stops before running | HTML repairs, XML and LaTeX stop | rejected | rejected by the parser |
| Semantic | when compiling, or at run time | validator, or silence | SQL rejects, graphs return nothing | needs a schema |
| Runtime | exception with a traceback | missing image or link | fails on one row | failure in the reading program |
| Logic | wrong output | wrong structure, looks fine | wrong or too many rows | valid but wrong values |
| Best tool | tests, debugger | validator | building in steps | formatter, schema |

The pattern is the same everywhere: the stricter the language, the earlier the
message. An early, unfriendly message is better than a late, silent error.

## 6.7 Common errors and debugging

- **Changing several things at once.** If it works afterwards, you do not know
  why. If it does not, you do not know what is new.
- **Editing another file than the one that runs.** Insert an obvious error. If
  nothing changes, this is the reason.
- 🟦 **Hiding errors.** `try: ... except: pass` in Python makes the message
  disappear and keeps the problem.
- 🟩 **An old version from the cache.** Reload the page with the *Shift* key held
  down.
- 🟧 **Testing on all data.** Add a `LIMIT` or a condition for one known case.
- 🟪 **Repairing the output.** If a program wrote the wrong file, repair the
  program. Otherwise the error returns tomorrow.

### Asking for help

A good question contains the smallest example that shows the problem, the
complete message *as text*, what you expected, and the version of the software.
Preparing such a question often reveals the answer.

## 6.8 Practice exercises

- **E6.1** Assign each to one of the four kinds: a missing bracket; a division by zero;
  a misspelled column name in SQL; a tax rate of 9 in place of 0.09.
- 🟦 **E6.2** Repair the function `average` of 6.2 so that an empty list returns `None`.
- 🟦 **E6.3** The message is `IndexError: list index out of range`. What do you print
  first?
- 🟩 **E6.4** A page is bold from the middle to the end. What do you search for?
- 🟧 **E6.5** A query returns no rows although it should. Describe three steps to find
  the reason.
- 🟪 **E6.6** A JSON file of 5000 lines has an error reported in the last line. What kind
  of mistake is likely, and how do you find it?
- 🟦 **E6.7** A Python program has the line `total = 10`, and below it, not indented,
  the line `+ 5`. What is the value of `total`? Repair the program without joining
  the two lines.

Solutions are in [appendix A](10-solutions.md#chapter-6).

## 6.9 Advanced (optional)

### 🟦 Handle an error on purpose

Catch the one error you expect, and nothing else:

```python
def read_grade(text):
    try:
        return float(text)
    except ValueError:
        return None

print([read_grade(t) for t in ["3.7", "", "4.0", "n/a"]])
```
```output
[3.7, None, 4.0, None]
```

A **debugger** stops a running program at any line and shows all variables.
Python includes one: write `breakpoint()` where you want to stop.

### 🟩 Errors as a service to readers

Browsers do not report missing alternative texts for images, but people who use
screen readers notice them. Accessibility checkers, such as *Lighthouse* in the
developer tools of Chrome, find errors that no parser can.

### 🟧 Let the database refuse wrong data

Constraints turn logic errors into messages. The table `enrollment` accepts
only grades from 0 to 4:

```sql
UPDATE enrollment SET grade = 5.0
WHERE student_id = 8 AND course_id = 'CS301';
```
```error
ERROR:  new row for relation "enrollment" violates check constraint "enrollment_grade_check"
DETAIL:  Failing row contains (8, CS301, 2024-08, 5.0).
```

### 🟪 Errors that no parser sees

Count before and after each conversion. In the shell, `wc -l` counts the lines
of a file:

```console
$ wc -l /data/students.csv
9 /data/students.csv
$ tail -n +2 /data/students.csv | cut -d, -f3 | grep -c '^$'
2
```

The second command counts the students without an email address.

---
title: "A. Solutions to the exercises"
description: "Solutions and hints for the exercises of all chapters."
weight: 10
---

# A. Solutions to the exercises

Many exercises have more than one good answer. If yours differs, run both.

## Chapter 1

**E1.1** `STAT310` and `ZZ000` are valid. The grammar knows the form, not the existing
departments. `BIO101` has three letters, `CS0001` four digits.

**E1.2** Change the first rule to `course-code = department number | department number
letter`.

🟦 **E1.3** Add a first case before the others:

```python
average = 3.95
if average >= 3.9:
    print("high honors")
elif average >= 3.5:
    print("honors")
else:
    print("regular")
```
```output
high honors
```

🟩 **E1.4** Below the first paragraph:

```html
<p>Offered by the Department of Computer Science.</p>
```

🟧 **E1.5** Only the condition changes. A missing grade is dropped by the comparison:

```sql
SELECT s.name, e.grade
FROM enrollment e
JOIN student s ON s.student_id = e.student_id
WHERE e.course_id = 'MATH101' AND e.grade >= 3.7
ORDER BY e.grade DESC;
```
```output
     name     | grade
--------------+-------
 Farah Haddad |   4.0
 Chen Li      |   3.7
(2 rows)
```

🟪 **E1.6** For example:

```json
{"name": "Eva Example", "program": "Biology", "courses": ["BIO101", "MATH101"]}
```

## Chapter 2

**E2.1** The last closing parenthesis, the one of `print(`.

🟦 **E2.2** A colon is missing after the list. A short body may stay on the same line:

```python
for g in [3.3, 4.0]: print(g)
```
```output
3.3
4.0
```

🟩 **E2.3** The second `<li>` should be `</li>`. The broken version is valid, because in
HTML the end tag `</li>` may be left out. It then means a second, empty item:

```html
<ul><li>Databases</li></ul>
```

🟩 **E2.4** In HTML, `&` and `<` need an escape. It is good style to escape `>` as well:

```html
<p>Profit &amp; loss: 100% &lt;done&gt;</p>
```
```latex
Profit \& loss: 100\% $<$done$>$
```

🟧 **E2.5** `FROM` is missing, and the text needs single quotes:

```sql
SELECT name FROM student WHERE program = 'Data Science';
```
```output
     name
--------------
 Amara Osei
 Chen Li
 Farah Haddad
(3 rows)
```

🟪 **E2.6** The key `name` needs quotes, the text needs double quotes, and the last comma
must go:

```json
{"name": "Chen Li", "email": null}
```

🟪 **E2.7** The field contains a comma and quotes, so it is quoted, and the inner quotes
are doubled:

```csv
course_id,title,credits
CS320,"The ""New"" Data, Part 1",3
```
```output
[
  {"course_id": "CS320", "title": "The \"New\" Data, Part 1", "credits": "3"}
]
```

**E2.8** The first line has a tab (`^I`) between the words, the second has three
spaces. The first line ends with LF, the second with CRLF (`^M$`), as on Windows.

## Chapter 3

**E3.1** `numberOfEnrolledStudents`, `NumberOfEnrolledStudents`,
`number_of_enrolled_students`, `NUMBER_OF_ENROLLED_STUDENTS`,
`number-of-enrolled-students`. Shorter is better: `enrolled_count`.

**E3.2** `HTTPS` and the domain name are equivalent in any case. The paths `/Courses`
and `/courses` may be different pages.

🟦 **E3.3** Capitals first. The function given as `key` is applied before comparing:

```python
print(sorted(["b", "A", "a", "B"]))
print(sorted(["b", "A", "a", "B"], key=str.casefold))
```
```output
['A', 'B', 'a', 'b']
['A', 'a', 'b', 'B']
```

🟩 **E3.4** All three are the same in HTML. In XML they are three different names, and
each would need an end tag or the form `<br/>`.

🟧 **E3.5** Lowercase the column and write the pattern in lowercase:

```sql
SELECT name FROM student WHERE lower(name) LIKE '%ha%';
```
```output
     name
--------------
 Farah Haddad
 Hana Sato
(2 rows)
```

🟪 **E3.6** Three.

## Chapter 4

**E4.1** Text, integer, text, date, boolean.

🟦 **E4.2** A text times a number repeats the text:

```python
print("4" * 3, 4 * 3, int("4") * 3)
```
```output
444 12 12
```

🟩 **E4.3** Leave the attribute out:

```html
<label><input type="checkbox"> enrolled</label>
```

🟧 **E4.4** With `IS NULL`:

```sql
SELECT student_id, course_id, term
FROM enrollment
WHERE grade IS NULL
ORDER BY student_id, course_id
LIMIT 3;
```
```output
 student_id | course_id |  term
------------+-----------+---------
          1 | CS340     | 2025-01
          2 | CS450     | 2025-01
          3 | CS201     | 2025-01
(3 rows)
```

🟪 **E4.5** Quotes make all of them texts:

```yaml
{answer: "yes", zip: "01234", version: "3.10"}
```
```output
{"answer": "yes", "zip": "01234", "version": "3.10"}
```

🟪 **E4.6** `null` says clearly that the grade is missing. The student number stays a
text:

```json
[
  {"student_no": "00123", "name": "Hana Sato", "grade": 4.0},
  {"student_no": "00124", "name": "Chen Li", "grade": null}
]
```

## Chapter 5

**E5.1** No single solution. If a course appears in two years, your tree needs it
twice. A graph would not.

🟦 **E5.2** `instructor["courses"][0]["id"]` gives `CS301`.

🟦 **E5.3** `['Hana']`. The result looks right by accident, which makes this error hard
to find.

🟩 **E5.4** The inner list belongs *inside* the `li` of its department:

```html
<ul>
  <li>Computer Science
    <ul><li>CS101</li><li>CS201</li></ul>
  </li>
  <li>Mathematics
    <ul><li>MATH101</li><li>MATH210</li></ul>
  </li>
</ul>
```

🟧 **E5.5** Three joins, and `DISTINCT` against duplicates:

```sql
SELECT DISTINCT s.name
FROM instructor i
JOIN course c     ON c.instructor_id = i.instructor_id
JOIN enrollment e ON e.course_id = c.course_id
JOIN student s    ON s.student_id = e.student_id
WHERE i.name = 'Jonas Weber'
ORDER BY s.name;
```
```output
     name
--------------
 Amara Osei
 Diego Ramos
 Farah Haddad
(3 rows)
```

🟪 **E5.6** An object with a list inside:

```json
{"dept": "CS", "courses": ["CS101", "CS201"]}
```

## Chapter 6

**E6.1** Syntax; runtime; semantic; logic.

🟦 **E6.2** Check the special case first:

```python
def average(grades):
    if not grades:
        return None
    return sum(grades) / len(grades)

print(average([]), average([3.0, 4.0]))
```
```output
None 3.5
```

🟦 **E6.3** The length of the list and the index that is used.

🟩 **E6.4** A `<strong>` or `<b>` without an end tag, near the place where the bold text
begins. A validator finds it.

🟧 **E6.5** Remove all conditions and count the rows. Add the conditions one at a time.
At the one that removes everything, compare its value with the stored data:
case, spaces, type.

🟪 **E6.6** A bracket or brace that was never closed. Load the file in an editor that
can fold blocks, or halve the text until the error disappears.

🟦 **E6.7** The value is 10, because `+ 5` is a statement of its own. Parentheses keep
the two lines together:

```python
total = (10
         + 5)
print(total)
```
```output
15
```

## Chapter 7

**E7.1** No single solution. Usually keywords, texts, numbers and comments have a color
each.

🟦 **E7.2** `(3.3 + 3.7 + 4.0) / 3` gives about 3.67. Without the parentheses, only the
last number is divided.

🟩 **E7.3** Depends on the page. Most large pages have some messages and work anyway.

🟧 **E7.4** For example:

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE course (id TEXT, credits INTEGER)")
db.execute("INSERT INTO course VALUES ('CS301', 3), ('CS101', 4)")
print(db.execute("SELECT sum(credits) FROM course").fetchone()[0])
```
```output
7
```

🟪 **E7.5** `b:2` lacks the space after the colon, so it is not a key with a value. That
is a syntax error at this place. The key `a` appears twice.

## Chapter 8

**E8.1** At least HTML, CSS and JavaScript in the browser, JSON on the way, a program
and SQL on the server. The title crosses every border between them.

🟦 **E8.2** The query sorts by average, so the first row is the best:
`print("best:", result[0][0])`.

🟩 **E8.3** Add `<p>Date: <!-- DATE --></p>` to the template, and a second `replace` to
the program.

🟧 **E8.4** A condition on a group belongs into `HAVING`:

```sql
SELECT course_id, count(grade) AS grades
FROM enrollment
WHERE grade IS NOT NULL
GROUP BY course_id
HAVING count(grade) >= 4
ORDER BY course_id;
```
```output
 course_id | grades
-----------+--------
 CS101     |      5
 MATH101   |      5
(2 rows)
```

🟧 In `report.sql`, add `HAVING count(*) >= 2` before `ORDER BY`.

🟪 **E8.5** The text is valid JSON. The database refuses the row because of the `CHECK`,
and the program stops.

🟪 **E8.6** The agreement about the keys. The program notices when it fills the
parameter `:course`, and stops with an error.

## Chapter 9

**E9.1** The commands are those of 9.1.

**E9.2** A good message names the change, for example *Reject grades above 4.0*. If you
cannot remember what `stuff` was, the point is made.

🟦 **E9.3** Ordinary, empty and single case:

```python
def credits_total(courses):
    return sum(c["credits"] for c in courses)

assert credits_total([{"credits": 3}, {"credits": 4}]) == 7
assert credits_total([]) == 0
assert credits_total([{"credits": 3}]) == 3
```

🟩 **E9.4** Frequent places are menus that open only with the mouse, and dialogs that
cannot be left.

🟧 **E9.5** For example `-- Students in any course of Jonas Weber, all terms`, and
`-- assumes that instructor names are unique`.

🟪 **E9.6** It should contain the meaning of every column, whether it can be empty
(`email` can), the format (`start_year` has four digits), the source and the
date.

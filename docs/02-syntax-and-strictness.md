---
title: "2. Syntax and strictness"
description: "Tokens, keywords, delimiters, whitespace, comments and escapes, with valid and invalid examples in 18 languages."
weight: 2
---

# 2. Syntax and strictness

> **Reading paths.** Read 2.1 first, then any of sections 2.2 to 2.5. Web
> developer: 🟩 🟦 🟪. Data analyst: 🟧 🟪. Full survey: all four.

## 2.1 Concepts

One missing character can make a text of a thousand lines invalid. This is not
unkindness. A parser that guessed would sometimes guess wrong, and nobody would
notice. Strictness is what lets you rely on the result.

### The building blocks

| Building block | What it is | Example |
|----------------|------------|---------|
| **Keyword** | A word with a fixed meaning | `if`, `SELECT`, `true` |
| **Identifier** | A name chosen by an author | `average`, `student` |
| **Literal** | A value written directly | `3.7`, `"Hana"` |
| **Operator** | A symbol that combines values | `+`, `>=`, `=` |
| **Delimiter** | A symbol that opens, closes or separates | `( )`, `{ }`, `,`, `;` |
| **Comment** | A note for people; the parser skips it | `# check this` |

### Five sources of strictness

1. **Exact words and symbols.** `SELECT`, not `SELCT`.
2. **Balanced delimiters.** What is opened must be closed, in reverse order.
   `( [ ] )` is balanced, `( [ ) ]` is not.
3. **Order.** Many languages fix the order of their parts, such as `SELECT`,
   then `FROM`, then `WHERE`.
4. **Punctuation.** A comma too many can be as wrong as a comma too few.
5. **Whitespace.** In most languages, spaces only separate words. In some, the
   **indentation**, the empty space at the beginning of a line, carries meaning.

### Escapes

A string ends at its closing quote. To put a quote *inside* a string, you must
tell the parser that this one does not count. This is called **escaping**. Two
methods are common: a backslash before the character (`"say \"hi\""`), or
writing the character twice (`'Dean''s list'`).

In many languages, a backslash can also stand for a character that is hard to
see or to type. `"\n"` is a string with one character, a line break.

### Characters you cannot see

The empty places in a text are characters too. Together they are called
**whitespace**:

| Character | Often written | What it does |
|-----------|---------------|--------------|
| Space | a space | Separates words |
| Tab | `\t` | Jumps to the next column position |
| Line feed | `\n` | Ends a line |
| Carriage return | `\r` | On Windows, stands before the line feed |

**Tab or spaces.** Lines can be indented with either. A tab is *one* character,
but its width depends on the program that shows it, often four or eight
columns. Two lines can look aligned on the screen and still begin with
different characters. A person sees no difference; a parser does. Use one kind
in the whole file. If you have no other rule to follow, use spaces.

**Line breaks.** A line break is a character as well. macOS and Linux end a line
with `\n`, called **LF**. Windows traditionally uses the two characters `\r\n`,
called **CRLF**. Most programs accept both, but some do not.

The command `cat -et` makes these characters visible. (`$` at the beginning of a
line marks a command, which is not part of it; `printf` writes the file.)

```console
$ printf 'CS301\tDatabases\r\n' > course.txt
$ cat course.txt
CS301	Databases
$ cat -et course.txt
CS301^IDatabases^M$
```

`^I` is the tab, `^M` the carriage return, and the last `$` the line feed.

### Questions for the core sections

1. How do I write a comment?
2. Is case significant? (Details in [chapter 3](03-case-and-naming.md).)
3. How do I represent a list or collection?
4. What does a syntax error look like?
5. What is the minimal valid example?

## 2.2 🟦 Programs core

| Language | Comment | Case significant? | List | Minimal valid program |
|----------|---------|-------------------|------|-----------------------|
| Python | `# note` | Yes | `[1, 2, 3]` | an empty file, or `print("hi")` |
| Java | `// note`, `/* note */` | Yes | `List.of(1, 2, 3)` | a class with a `main` method |
| JavaScript | `// note`, `/* note */` | Yes | `[1, 2, 3]` | an empty file, or `console.log("hi")` |
| Bash | `# note` | Yes | `(1 2 3)` | an empty file, or `echo hi` |
| Julia | `# note`, `#= note =#` | Yes | `[1, 2, 3]` | an empty file, or `println("hi")` |
| Prolog | `% note`, `/* note */` | Yes, with a meaning | `[1, 2, 3]` | one fact: `student(hana).` |

### Blocks: indentation or braces

Python uses the indentation to decide what belongs to the `if`:

```python
grade = 4.0
if grade >= 3.7:
    print("excellent")   # inside the if
print("done")            # after the if
```
```output
excellent
done
```

Most other languages mark the block with symbols or words, and the indentation
is only for the reader:

```java
public class Main {
    public static void main(String[] args) {
        double grade = 4.0;
        if (grade >= 3.7) {
            System.out.println("excellent");
        }
        System.out.println("done");
    }
}
```
```output
excellent
done
```
```julia
grade = 4.0
if grade >= 3.7
    println("excellent")
end
println("done")
```
```output
excellent
done
```

### What a syntax error looks like

A colon is missing after the condition:

```python
grade = 4.0
if grade >= 3.7
    print("excellent")
```
```error
  File "main.py", line 2
    if grade >= 3.7
                   ^
SyntaxError: expected ':'
```

The message has three useful parts: the line number, a marker `^` below the
position, and the reason. The same kind of mistake in Java, a missing
semicolon:

```java
public class Main {
    public static void main(String[] args) {
        double grade = 4.0
        System.out.println(grade);
    }
}
```
```error
Main.java:3: error: ';' expected
        double grade = 4.0
                          ^
1 error
error: compilation failed
```

A missing indentation is an error in Python as well:

```python
if 4.0 >= 3.7:
print("excellent")
```
```error
  File "main.py", line 2
    print("excellent")
    ^
IndentationError: expected an indented block after 'if' statement on line 1
```

### Whitespace surprises

The last two lines of this Python program can look aligned. The first of them
begins with a tab, the second with eight spaces:

```python
grade = 3.9
if grade >= 3.7:
	print("excellent")
        print("well done")
```
```error
  File "main.py", line 4
    print("well done")
TabError: inconsistent use of tabs and spaces in indentation
```

In Bash, a space separates a command from its arguments. So an assignment must
have no spaces around `=`:

```bash
course = "CS301"
echo "$course"
```
```output
main.sh: line 1: course: command not found
```

Bash looked for a command named `course`, complained, and then *continued* with
the next line. A shell script does not stop at an error unless you tell it to,
with `set -e`:

```bash
set -e
course = "CS301"
echo "never printed"
```
```error
main.sh: line 2: course: command not found
```

## 2.3 🟩 Markup core

| Language | Comment | Case significant? | List | Minimal valid document |
|----------|---------|-------------------|------|------------------------|
| HTML | `<!-- note -->` | No, for tags and attributes | `<ul><li>one</li></ul>` | `<!DOCTYPE html><title>Hi</title>` |
| Markdown | none of its own | Hardly matters | `- one` | any text, even an empty file |
| XML | `<!-- note -->` | Yes | a repeated element | `<course/>` |
| LaTeX | `% note` | Yes | `\begin{itemize} \item one \end{itemize}` | a class, `\begin{document}`, some text, `\end{document}` |

A small HTML page in full. The tags `html`, `head` and `body` may be left
out, because the parser can infer them:

```html
<!DOCTYPE html>
<title>CS301</title>
<!-- the instructor is not listed yet -->
<ul>
  <li>Databases</li>
  <li>3 credits</li>
</ul>
```

### Balanced tags

Elements must be closed in reverse order. This text crosses them:

```html
<p>Taught by <em>Kavya <strong>Rao</em></strong></p>
```
```error
line 1 column 24 - Warning: replacing unexpected em with </em>
line 1 column 40 - Warning: inserting implicit <strong>
line 1 column 40 - Warning: trimming empty <strong>
```

These messages come from the checker HTML Tidy. A browser would show no message
at all, because the HTML standard says in detail how to repair broken text. An
XML parser is not allowed to repair anything:

```xml
<course>
  <title>Databases</title>
  <instructor>Kavya Rao
</course>
```
```error
data.xml:4: parser error : Opening and ending tag mismatch: instructor line 3 and course
</course>
         ^
data.xml:5: parser error : Premature end of data in tag course line 1
```

### Characters with a job

`<` starts a tag, so a literal `<` in the text must be escaped as `&lt;`, and
`&` as `&amp;`:

```html
<p>Grades &lt; 2.0 need a talk with R&amp;D.</p>
```
```xml
<note>Grades &lt; 2.0 need a talk with R&amp;D.</note>
```

LaTeX reserves other characters, among them `%`, `&`, `_`, `#` and `$`. An
unescaped `%` is no error, but it silently removes the rest of the line:

```latex
Tuition rises by 5% next year.

Tuition rises by 5\% next year.
```
```output
Tuition rises by 5
Tuition rises by 5% next year.
```

### Markdown never complains

By its specification, *every* text is valid Markdown. A mistake gives a
different document instead of an error. Here a space is missing after `#`:

```markdown
#Databases

# Databases
```
```output
<p>#Databases</p>
<h1>Databases</h1>
```

The output is the HTML that Markdown is converted to. The first line became an
ordinary paragraph.

Many Markdown converters accept HTML comments, because they let HTML pass
through.

## 2.4 🟧 Query core

| Language | Comment | Case significant? | List | Minimal valid query |
|----------|---------|-------------------|------|---------------------|
| SQL | `-- note`, `/* note */` | No, for keywords | `(1, 2, 3)` after `IN` | `SELECT 1;` in most systems |
| SPARQL | `# note` | No, for keywords; yes, for names | `(1 2 3)` in data, `IN (1, 2, 3)` in filters | `ASK {}` |
| Cypher | `// note`, `/* note */` | No, for keywords; yes, for names | `[1, 2, 3]` | `RETURN 1` |

### Order of the clauses

The clauses of an SQL query have a fixed order, and each may appear once:

```sql
SELECT name, program          -- which columns
FROM student                  -- which table
WHERE start_year = 2023       -- which rows
ORDER BY name                 -- in which order
LIMIT 2;                      -- how many
```
```output
    name    |     program
------------+------------------
 Amara Osei | Data Science
 Ben Carter | Computer Science
(2 rows)
```

Swap two of them, and the query is no longer SQL:

```sql
SELECT name, program
WHERE start_year = 2023
FROM student;
```
```error
ERROR:  syntax error at or near "FROM"
LINE 3: FROM student;
        ^
```

Line breaks and indentation are free. The whole query could stand on one line.

### What a syntax error looks like

A misspelled keyword in each language:

```sql
SELCT name FROM student;
```
```error
ERROR:  syntax error at or near "SELCT"
LINE 1: SELCT name FROM student;
        ^
```
```sparql
PREFIX : <http://example.org/uni#>
SELCT ?name WHERE { ?s :name ?name }
```
```error
Expected {SelectQuery | ConstructQuery | DescribeQuery | AskQuery}, found 'SELCT' (line:2, col:1)
```
```cypher
MATCH (s:Student) RETRUN s.name
```
```error
Invalid input 'RETRUN': expected a graph pattern, comma, 'ORDER BY', ... (line 1, column 19 (offset: 18))
"MATCH (s:Student) RETRUN s.name"
                   ^
```

All three give a position. Cypher also lists what would have been possible; the
list is shortened here. The parser marks the place where it could not
continue, which may be *after* the real mistake.

### Quotes are not interchangeable

In SQL, single quotes enclose text, and double quotes enclose names. The next
query asks for a *column* called `CS301`:

```sql
SELECT title FROM course WHERE course_id = "CS301";
```
```error
ERROR:  column "CS301" does not exist
LINE 1: SELECT title FROM course WHERE course_id = "CS301";
                                                   ^
```

A quote inside a text is written twice:

```sql
SELECT 'Dean''s list' AS label;
```
```output
    label
-------------
 Dean's list
(1 row)
```
```cypher
RETURN 'Dean\'s list' AS label
```
```output
label
-----------
Dean's list
```

Cypher uses the backslash instead, and accepts single and double quotes alike.

## 2.5 🟪 Data core

| Language | Comment | Case significant? | List | Minimal valid text |
|----------|---------|-------------------|------|--------------------|
| JSON | none | Yes | `[1, 2, 3]` | any single value: `1` or `{}` |
| YAML | `# note` | Yes | `[1, 2, 3]` or lines with `- ` | an empty file, or `a: 1` |
| TOML | `# note` | Yes | `[1, 2, 3]` | an empty file |
| CSV | none | Yes, it is all data | one row per item | a header line |
| Turtle | `# note` | Yes, for names | `(1 2 3)` | an empty file, or one statement |

### JSON: small and strict

The complete rules of JSON fit on a card. Keys need double quotes, strings need
double quotes, and no comma may follow the last item:

```json
{
  "id": "CS301",
  "credits": 3,
}
```
```error
Expecting property name enclosed in double quotes: line 4 column 1 (char 35)
```

```json
{'id': 'CS301'}
```
```error
Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

Read the message against the text. The parser had seen a comma, so it expected
another key, and found `}`. JSON has no comments either:

```json
{
  "credits": 3   // for now
}
```
```error
Expecting ',' delimiter: line 2 column 18 (char 19)
```

### YAML and TOML: made for people

Both allow comments and need few quotes. The output below an example is the
data that the parser returns, written as JSON.

```yaml
# structure by indentation
course:
  id: CS301
  credits: 3
  topics:
    - SQL
    - SPARQL
```
```output
{"course": {"id": "CS301", "credits": 3, "topics": ["SQL", "SPARQL"]}}
```
```toml
# structure by [section] headers
[course]
id = "CS301"
credits = 3
topics = ["SQL", "SPARQL"]
```
```output
{"course": {"id": "CS301", "credits": 3, "topics": ["SQL", "SPARQL"]}}
```

In YAML the indentation *is* the structure. One space too few or too many
changes the meaning or breaks the text:

```yaml
course:
  id: CS301
   credits: 3
```
```error
mapping values are not allowed here
  in data.yaml, line 3, column 11:
       credits: 3
              ^
```

The indentation must consist of spaces. A tab is an error, even if it looks the
same:

```yaml
course:
	id: CS301
```
```error
while scanning for the next token
found character '\t' that cannot start any token
  in data.yaml, line 2, column 1:
    	id: CS301
    ^
```

TOML insists on quotes around text:

```toml
id = CS301
```
```error
Invalid value (at line 1, column 6)
```

### CSV: one table, two rules

Every row has the same number of fields, separated by commas. A field that
contains a comma needs double quotes:

```csv
course_id,title,credits
CS301,Databases,3
CS310,"Data, Ethics and Law",2
```
```output
[
  {"course_id": "CS301", "title": "Databases", "credits": "3"},
  {"course_id": "CS310", "title": "Data, Ethics and Law", "credits": "2"}
]
```

Without the quotes, the comma in the title starts a new field:

```csv
course_id,title,credits
CS310,Data, Ethics and Law,2
```
```error
data row 1: Expected 3 columns, found 4 columns
```

This message comes from the checker `csvclean`. Many programs load such a file
without a word and put `2` into a fourth column.

### Turtle: sentences with a full stop

A Turtle statement ends with a period. A semicolon continues with the same
subject, a comma with the same subject and predicate:

```turtle
@prefix : <http://example.org/uni#> .
:CS301 :title "Databases" ;
       :credits 3 ;
       :requires :CS201 .
```
```output
3 triples
```
```turtle
@prefix : <http://example.org/uni#> .
:CS301 :title "Databases" ;
       :credits 3
:CS201 :title "Data Structures" .
```
```error
line 4: Bad syntax (expected '.' or '}' or ']' at end of statement)
```

## 2.6 ⚖️ Similarities and differences

| Question | 🟦 Programs | 🟩 Markup | 🟧 Query | 🟪 Data |
|----------|------------|----------|---------|--------|
| Comment | `#`, `//`, `%` | `<!-- -->`, `%` | `--`, `#`, `//` | `#`, or none (JSON, CSV) |
| Collection | `[1, 2, 3]` mostly | repeated elements | `(1, 2, 3)` or `[1, 2, 3]` | `[1, 2, 3]`, rows |
| Structure shown by | braces, `end` or indentation | tags, environments | clause keywords | braces, indentation, headers |
| Whitespace matters in | Python, Bash | Markdown | none of the three | YAML, CSV fields |
| Quote inside a string | `\"` mostly | `&quot;` | `''` in SQL, `\'` in Cypher | `\"` in JSON, `""` in CSV |
| Reaction to an error | stops, except Bash | HTML repairs, XML stops | stops | stops, CSV often goes on |

Two languages with the same symbol may use it for different things. `#` starts
a comment in Python and a heading in Markdown. `%` starts a comment in LaTeX
and Prolog and is an operator in Java.

## 2.7 Common errors and debugging

- **Unclosed delimiter.** The error is reported far below the mistake, often on
  the last line, because the parser keeps waiting for the closing symbol. Look
  *before* the reported line.
- **Smart quotes.** Word processors and chat programs replace `"` by `“` and
  `”`. To a parser these are ordinary characters, not quotes.
- **Invisible differences.** A line looks right and is still rejected. Let the
  editor show the whitespace ([chapter 7](07-tools.md#a-code-editor-not-a-word-processor)),
  and look for tabs between spaces.
- 🟦 **A script from Windows.** Bash takes the `\r` at the end of a line for a part
  of the command, and reports `$'\r': command not found`. Save the file with LF
  line endings.
- 🟦 **`=` and `==`.** One assigns, two compare. Python rejects `if x = 3:`, while
  JavaScript accepts `if (x = 3)` and always takes the branch.
- 🟩 **Forgotten slash.** `<strong>` in place of `</strong>` makes the rest of the
  page bold.
- 🟧 **Comma before `FROM`.** `SELECT name, FROM student` is a typical leftover
  after deleting a column.
- 🟪 **Trailing comma.** Allowed in Python lists and in TOML arrays, forbidden in
  JSON.

Smart quotes in Python give an unusually clear message:

```python
print(“excellent”)
```
```error
  File "main.py", line 1
    print(“excellent”)
          ^
SyntaxError: invalid character '“' (U+201C)
```

## 2.8 Practice exercises

- **E2.1** Without running it, say which delimiter is missing: `print(max([3.3, 4.0])`.
- 🟦 **E2.2** Repair this Python program: `for g in [3.3, 4.0] print(g)`.
- 🟩 **E2.3** Repair this HTML: `<ul><li>Databases<li></ul>`. Then find out why a checker
  may accept even the broken version.
- 🟩 **E2.4** Write the sentence `Profit & loss: 100% <done>` once in HTML and once in
  LaTeX.
- 🟧 **E2.5** Repair this query: `SELECT name student WHERE program = "Data Science"`.
  It has two mistakes.
- 🟪 **E2.6** Repair this JSON text: `{name: 'Chen Li', "email": null,}`. It has three
  mistakes.
- 🟪 **E2.7** Write a CSV row for a course with the title `The "New" Data, Part 1`.
- **E2.8** Two lines look the same on the screen. `cat -et` shows them as
  `CS301^IDatabases$` and `CS301   Databases^M$`. Name two differences.

Solutions are in [appendix A](10-solutions.md#chapter-2).

## 2.9 Advanced (optional)

### 🟦 Look at the tokens

Python can show the first step of its parser:

```python
import io, tokenize
code = "if g >= 3.7: pass"
for t in tokenize.generate_tokens(io.StringIO(code).readline):
    print(tokenize.tok_name[t.type], repr(t.string))
```
```output
NAME 'if'
NAME 'g'
OP '>='
NUMBER '3.7'
OP ':'
NAME 'pass'
NEWLINE ''
ENDMARKER ''
```

`>=` is one token, not two. This is why `> =` with a space is an error.

### 🟩 Why HTML forgives

Early browsers competed to display as many pages as possible, valid or not. The
current HTML standard describes the repair step by step, so that all browsers
build the same tree from the same broken text. XML was designed later with the
opposite rule: a parser must stop at the first error.

### 🟧 Strings and injection

A program that pastes user input into a query lets the *user* write syntax. If
the name typed is `x' OR '1'='1`, the pasted query becomes:

```sql
SELECT count(*) FROM student
WHERE name = 'x' OR '1'='1';
```
```output
 count
-------
     8
(1 row)
```

The condition is now true for all rows. The attack is called **SQL injection**.
The remedy is to send values separately from the query text, as *parameters*;
[chapter 8](08-working-together.md) shows how.

### 🟪 Multi-line strings

YAML has two notations for long text. `|` keeps the line breaks, `>` turns them
into spaces:

```yaml
kept: |
  first line
  second line
folded: >
  first line
  second line
```
```output
{
  "kept": "first line\nsecond line\n",
  "folded": "first line second line\n"
}
```

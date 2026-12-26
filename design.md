# Summarize this as a detailed design document in markdown format

````markdown
# Design Document: Formal Languages Tutorial (Modular, Category-Selectable)

**Version:** 0.1 (draft)
**Date:** 2026-12-25
**Status:** Proposed

---

## 1. Purpose and Goals

Teach beginners what formal languages are and how to work with them. The tutorial covers programming, markup, query and data languages. Its central lessons are:

- Formal languages have strict, precisely defined syntax.
- Case sensitivity varies by language and by context.
- Common vocabulary, error types and good habits apply across languages.

Readers choose which language categories they see. The structure follows the existing database-query tutorial (SQL, SPARQL, Cypher): independent core sections, then a comparison, then advanced material.

### Non-goals
- It is not a full reference for any single language.
- It is not a computability or formal-language-theory course. Grammars and parsers are introduced only at a practical level.

### Audience
- Primary: university students new to programming and data technologies.
- Secondary: instructors reusing chapters as course modules.

---

## 2. Terminology

| Term | Definition |
|---|---|
| Formal language | A language with a precisely defined grammar, unlike natural language |
| Syntax | The form: which symbol combinations are valid |
| Semantics | The meaning of valid constructs |
| Grammar | The rules defining valid token combinations (commonly regular expressions for tokens, BNF for structure) |
| Parser | Software that checks text against a grammar |
| Declarative / imperative | Declarative languages state *what* is wanted. Imperative languages state *how* to do it |
| DSL | Domain-specific language built for a narrow task |

---

## 3. Language Categories

Each language has one home category, with cross-references where it overlaps.

| Tag | Category | Languages | Role |
|---|---|---|---|
| 🟦 | Programming and scripting | Python, Java, JavaScript, Bash, Julia, Prolog | Express logic and algorithms |
| 🟩 | Markup and document | HTML, Markdown, XML, LaTeX | Structure and present content, with no algorithmic logic |
| 🟧 | Query | SQL, SPARQL, Cypher | Retrieve and manipulate data declaratively |
| 🟪 | Data and configuration formats | JSON, YAML, TOML, CSV, Turtle/RDF | Represent and exchange data |

### Boundary cases
- XML is markup but is often used as a data format.
- XSLT is Turing-complete but is built on XML.
- Prolog is nearly pure data.
- SPARQL queries RDF, which Turtle serializes.
- YAML's name notwithstanding, it is a data serialization language rather than document markup.

Guideline: classify by role, and note overlaps in a "See also" line.

---

## 4. Chapter Architecture

Every chapter uses the same nine sections in a fixed order.

| # | Section | Scope | Dependency |
|---|---|---|---|
| 1 | Concepts | Shared, language-neutral | Required for all |
| 2 | 🟦 Programs core | Category-specific | Independent |
| 3 | 🟩 Markup core | Category-specific | Independent |
| 4 | 🟧 Query core | Category-specific | Independent |
| 5 | 🟪 Data core | Category-specific | Independent |
| 6 | Similarities and differences | One table across all four categories | Uses the sections read |
| 7 | Common errors and debugging | Tagged by category | Uses the sections read |
| 8 | Practice exercises | Tagged by category | Uses the sections read |
| 9 | Advanced (optional) | One subsection per category | Follows the matching core section |

### Reading paths
Each chapter opens with a box listing suggested paths, for example:
- Web developer: 🟩 + 🟦 + 🟪
- Data analyst: 🟧 + 🟪
- Full survey: all four

### Chapter template

```markdown
# Chapter N: Title

> Reading paths: 🟦 Programs · 🟩 Markup · 🟧 Query · 🟪 Data
> Pick any combination of Sections 2–5.

## 1. Concepts (everyone)
## 2. 🟦 Programs core
## 3. 🟩 Markup core
## 4. 🟧 Query core
## 5. 🟪 Data core
## 6. Similarities and differences
## 7. Common errors and debugging
## 8. Practice exercises
## 9. Advanced (optional)
```

---

## 5. Chapter Plan

| Ch. | Title | Key content |
|---|---|---|
| 1 | What is a formal language? | Syntax vs. semantics, grammar, parser, the four categories, one "hello world" per category |
| 2 | Syntax and strictness | Tokens, keywords, delimiters, whitespace, comments, escapes, valid vs. invalid examples |
| 3 | Case sensitivity and naming | Case rules per language, collation, file and URL case rules, naming conventions |
| 4 | Values and data types | Strings, numbers, booleans, null, and how JSON and SQL types compare |
| 5 | Structure and nesting | Blocks, trees, tables, graphs (DOM, JSON objects, SQL rows, Cypher/RDF) |
| 6 | Reading and writing errors | Syntax, semantic, runtime and logic errors, and how to read messages |
| 7 | Tools of the trade | Editors, linters, formatters, validators, REPLs and playgrounds |
| 8 | How the categories work together | One small app using HTML, Python/JS, SQL and JSON |
| 9 | Good habits | Version control, testing, documentation, reproducible examples, plain-text editing |

---

## 6. Content Specifications

### 6.1 Strict syntax (Chapter 2)
Readers learn that a parser needs:
- Exact keywords and symbols (`SELECT`, not `SELCT`).
- Balanced delimiters (parentheses, braces, brackets, quotes, tags).
- Correct clause and element order (for example `SELECT … FROM … WHERE`).
- Valid punctuation (JSON needs double-quoted keys and forbids trailing commas).
- Whitespace rules (significant in Python and YAML, conventional in most others).

### 6.2 Case sensitivity (Chapter 3)

| Language | Rule |
|---|---|
| C, C++, Java, C#, Ruby, Python, Swift | Case-sensitive identifiers |
| JSON | Case-sensitive for both field names and data |
| SQL | Keywords and identifiers are case-insensitive. Stored data and comparisons depend on the vendor and collation |
| HTML | Tag and attribute names are technically case-insensitive, but lowercase is the convention |
| Fortran, Ada, Pascal, most BASICs | Case-insensitive |
| PHP | Mixed: variables are case-sensitive, functions are not |
| Haskell, Prolog, Go | Capitalization carries meaning (Prolog: `Foo` is a variable, `foo` an atom) |

The chapter also covers:
- Domain names are case-insensitive, but URL paths generally are not.
- File systems differ: Linux is case-sensitive, macOS and Windows are typically case-insensitive by default.
- Conventions: `camelCase`, `PascalCase`, `snake_case`, `UPPER_CASE`.

### 6.3 Error taxonomy (Chapter 6)
1. Lexical/syntax error: the text breaks the grammar.
2. Semantic error: the grammar is valid but the meaning is not.
3. Runtime error: the program fails during execution.
4. Logic error: the program runs but produces wrong results.

Debugging guidance: read the first error first, check the lines before the reported one, and shrink the problem until it works.

### 6.4 Habits (Chapter 9)
- Use a code editor with syntax highlighting, linting and formatting.
- Type examples rather than pasting them, and never use smart quotes in code.
- Run small pieces often, using a REPL or playground.
- Consult the official specification or documentation.
- Use Git so changes can be undone.

---

## 7. Authoring Conventions

### Running domain
Reuse the university course dataset from the database tutorial: Students, Courses, Instructors and Enrollments (with grade and term). One fact can appear as a Python object, an HTML table row, a SQL row and a JSON document.

### Fixed question set
Each core section answers the same questions:
1. How do I write a comment?
2. Is case significant?
3. How do I represent a list or collection?
4. What does a syntax error look like?
5. What is the minimal valid example?

Section 6 tables are built directly from these answers.

### Visual tags
Use 🟦 🟩 🟧 🟪 on headings and code-block captions so readers can skim to their category.

### Code blocks
- Every runnable example is tested.
- Intentionally broken snippets are marked `# expect: error`, with the expected message shown.

---

## 8. Delivery and Tooling

| Concern | Approach |
|---|---|
| Format | Markdown source in a Git repository |
| Site generator | MkDocs Material or Docusaurus |
| Category selection | Content tabs (`=== "HTML"`) or a checkbox filter that hides unselected categories. In plain Markdown, headings and tags suffice |
| Example verification | CI runs every code block in pinned Docker images and compares output with the expected output |
| Linting | Markdown linter, plus language-specific linters for example code |
| Versioning | Tagged releases per semester or course offering |

---

## 9. Quality Criteria

- Every chapter follows the nine-section template.
- Sections 2–5 can be read independently in any order.
- All runnable examples pass CI.
- Every category's core section answers the fixed question set.
- A reader who skips a category still gets a complete chapter, with no references to unread sections except through "See also" links.

---

## 10. Risks and Open Questions

| Item | Notes |
|---|---|
| Overlapping languages | Decide each language's home category and keep the "See also" lines consistent |
| Language scope creep | Cap each category at the listed languages for the first release |
| Maintenance load | Tested examples across many languages need pinned versions and periodic updates |
| Depth vs. breadth | Core sections stay short, with detail pushed to the advanced section |
| Filtering support | Confirm the chosen site generator supports tabs or filtering before committing |

---

## 11. Next Steps

1. Approve the four categories and the language list.
2. Draft Chapter 2 (Syntax and strictness) as the pilot, with tested examples for every category.
3. Build the CI harness and Docker images.
4. Draft the remaining chapters in plan order.
5. Pilot with a class and revise from feedback.
````


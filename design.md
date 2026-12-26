# Summarize this as a detailed design document in markdown format

````markdown
# Design Document: Formal Languages Tutorial (Modular, Category-Selectable)

**Version:** 0.2
**Date:** 2026-12-25
**Status:** Open questions decided (Section 10); first release in progress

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
- XSLT is Turing-complete but is written in XML. It is mentioned, not taught.
- A Prolog program is made of facts and rules, and the facts look like data.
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
- Intentionally broken snippets are followed by an `error` block with the expected message (Section 10.3).

---

## 8. Delivery and Tooling

| Concern | Approach |
|---|---|
| Format | Markdown source in a Git repository |
| Site generator | Hugo, theme-free, deployed to GitHub Pages; the same Markdown is exported to DokuWiki |
| Category selection | A checkbox switch on the website; one page per category in the wiki (Section 10.5) |
| Example verification | `tools/test-docs.py` runs every code block in pinned Docker images and compares the output, locally and in CI |
| Linting | Markdown linter, plus language-specific linters for example code |
| Versioning | Tagged releases per semester or course offering |

---

## 9. Quality Criteria

- Every chapter follows the nine-section template.
- Sections 2–5 can be read independently in any order.
- All runnable examples pass CI.
- Every category's core section answers the question set of its chapter (Section 10.4).
- A reader who skips a category still gets a complete chapter, with no references to unread sections except through "See also" links.

---

## 10. Decisions on the Open Questions

Decided 2026-12-26.

### 10.1 Overlapping languages: one home category, decided by role
The home category is the job a language was designed for. A "See also" line in the home section names the other role. No language is taught twice.

| Language | Home | See also | Reason |
|---|---|---|---|
| XML | 🟩 Markup | 🟪 Data | Same tree and tag syntax as HTML, so the two are taught together |
| Markdown | 🟩 Markup | | |
| Prolog | 🟦 Programs | 🟪 Data, 🟧 Query | Facts look like data and goals like queries, but it is a general programming language |
| Bash | 🟦 Programs | | Also the language of the command line in Chapter 7 |
| Turtle/RDF | 🟪 Data | 🟧 Query (SPARQL) | It serializes data; SPARQL patterns reuse its syntax |
| SPARQL, Cypher, SQL | 🟧 Query | | Their data-definition parts stay in 🟧 |
| YAML, TOML | 🟪 Data | | Serialization, whatever the name says |
| JSON | 🟪 Data | 🟦 Programs (JavaScript) | Syntax derived from JavaScript, used by every language |

### 10.2 Scope: the 18 listed languages, frozen for the first release
Python, Java, JavaScript, Bash, Julia, Prolog; HTML, Markdown, XML, LaTeX; SQL, SPARQL, Cypher; JSON, YAML, TOML, CSV, Turtle. Other languages (C, PHP, Go, XSLT, CSS, regular expressions) may appear in a sentence or a table row, never as a tested example. Each category has a lead language that carries the explanation: Python, HTML, SQL, JSON. The others appear where they differ. Adding a language means adding a runner to the test tool first.

### 10.3 Maintenance: one pinned toolbox, every example executed
`docker-compose.yml` starts three pinned containers: a toolbox (all command-line languages), PostgreSQL and Neo4j. SPARQL and Turtle use rdflib inside the toolbox. `tools/test-docs.py` runs every code block, compares the printed output, and can rewrite it (`--update`) after a version change. The same command runs in GitHub Actions. Versions are reviewed once per semester, with the tagged release.

Broken examples are followed by an `error` block instead of an `output` block. This replaces the `# expect: error` comment of Section 7, because JSON, CSV and Markdown have no comments. The test fails if such an example succeeds.

### 10.4 Depth and breadth: a budget for core sections
A core section answers the questions of its chapter, and nothing else. Anything that needs a second concept goes to the advanced section.

The fixed question set of Section 7 is answered in full, for all 18 languages, in Chapter 2. Repeating it in nine chapters would repeat the same answers, so every other chapter states its own short question set in its Concepts section, and all four core sections answer that one.

### 10.5 Filtering: Hugo with a category switch; one wiki page per category
The site generator is **Hugo** (GitHub Pages), not MkDocs or Docusaurus. Filtering is confirmed: the companion database tutorial already does it with plain Markdown and a small script.

- Website: four checkboxes on every page hide unselected categories. The choice is remembered and can be linked (`?show=query,data`).
- DokuWiki: no switch is possible, so each page is written five times: complete, and once per category.
- Both apply the same rules to the squares in headings, paragraphs, list items, table rows and column headers. The Markdown contains no shortcodes or HTML.

### 10.6 Remaining risks

| Item | Notes |
|---|---|
| Side-by-side wiki columns | DokuWiki tables are narrow; keep example lines below about 60 characters |
| Error messages change with versions | Pinned versions, and `--update` after an upgrade |
| Notebooks | Not part of this tutorial |

---

## 11. Next Steps

1. Review the decisions in Section 10 and the first release of all nine chapters.
2. Publish: enable GitHub Pages, add the DNS record, push.
3. Pilot with a class and revise from feedback.
````


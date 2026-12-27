# Formal Languages: a tutorial for beginners

What formal languages are and how to work with them, with 18 languages in four
categories: 🟦 programs, 🟩 markup, 🟧 query and 🟪 data. Readers choose which
categories they see.

- Website: https://formal-languages.molnar.ai (Hugo, GitHub Pages)
- ARC wiki: namespace `tutorials:formal-languages` (DokuWiki)
- Design and decisions: [design.md](design.md)

## Layout

| Path | Content |
|------|---------|
| `docs/` | The chapters in plain Markdown, the source of the website and the wiki |
| `data/` | The university data set, shared with the database tutorial |
| `docker/`, `docker-compose.yml` | All languages in pinned versions, for the tests |
| `tools/` | Building, testing and publishing |

## Writing

`docs/` is plain Markdown without shortcodes or HTML. These conventions decide
what belongs to a category, on the website (`tools/hugo/static/categories.js`)
and in the wiki export (`tools/dokuwiki-category.py`):

| Markdown | Effect |
|----------|--------|
| Heading with a square | The whole section belongs to that category |
| Heading with ⚖️ | Comparison; hidden when only one category is chosen |
| Paragraph, list item or table row that starts with a square | Belongs to that category |
| Table column whose header starts with a square | Hidden with its category |
| Fenced code block | Belongs to the category of its language; adjacent blocks in different languages stand side by side |
| Fenced `output` or `error` block | Result or error message of the block before it |
| Fenced `console` block | `$ command` lines with their output |

Exercises carry their number in the text (**E2.3**), because lists are
renumbered when items are hidden.

After a change:

```bash
docker compose up -d --build --wait      # once; the first build takes a few minutes
tools/test-docs.py                       # run all examples and compare the results
tools/test-docs.py --update 03           # or write the real results into chapter 3
tools/build-hugo.sh serve                # preview on http://localhost:1313
```

`tools/test-docs.py --help` lists the words that control a test: `no-test`,
`volatile`, `file=NAME`, `save`. GitHub Actions runs the same tests.

## Look of the website

Layouts and styles come from the shared theme
[molnar-hugo-theme](https://github.com/molnarai/molnar-hugo-theme); `tools/hugo` holds only
the settings and the category switch. `tools/hugo/go.mod` pins the theme's version. The first build
downloads it, which needs [Go](https://go.dev). To take the newest version:

```bash
cd tools/hugo && hugo mod get -u github.com/molnarai/molnar-hugo-theme && hugo mod tidy
```

## Publishing

Pushing `main` to GitHub builds the site. The pre-push hook also converts
`docs/` for the ARC wiki and pushes to `dokuwiki-arc-content`; this needs the
campus network or the VPN. The wiki has no switch, so each page is written five
times: complete, and once per category in `:programs`, `:markup`, `:query` and
`:data`. These namespaces are generated; do not edit them in the wiki. Pages of
renamed or deleted chapters are reported and have to be removed by hand.

```bash
git config core.hooksPath tools/git-hooks           # once per clone
SKIP_DOKUWIKI=1 git push                            # push without the wiki
DOKUWIKI_REPO=/path/to/any/git/repo tools/publish-dokuwiki.sh   # dry run
```

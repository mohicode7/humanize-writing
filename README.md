# Humanize Writing

[![Validation](https://github.com/mohicode7/humanize-writing/actions/workflows/validate.yml/badge.svg)](https://github.com/mohicode7/humanize-writing/actions/workflows/validate.yml)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/license-CC_BY--SA_4.0-blue.svg)](LICENSE)

A reusable agent skill for clear, specific prose that keeps the author's voice and factual meaning.

Humanize Writing combines the 26 editing patterns in [Humanizer](https://github.com/blader/humanizer) with source and publication checks from Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). It supports drafting, rewriting, auditing, and editing prose in files.

## What it does

- Removes empty staging, inflated claims, repetition, and generic phrasing.
- Preserves names, numbers, dates, conditions, uncertainty, citations, and distinct claims.
- Matches a supplied writing sample while keeping natural informality and deliberate stylistic choices.
- Flags missing evidence, fabricated details, placeholder text, and citation problems.
- Adapts to the genre and reader instead of applying word or punctuation bans.
- Returns finished prose by default, with notes when a material change or unresolved factual issue needs attention.

The skill is instructions and reference material, not an executable writing service. The host agent supplies the model, file access, and any browsing tools. The skill itself has no runtime dependencies.

## Quick start

Install with the [Skills CLI](https://skills.sh/docs/cli), which requires Node.js and npm:

```bash
npx skills add mohicode7/humanize-writing --global --agent codex
```

Then invoke it in Codex:

```text
Use $humanize-writing to improve this draft. Preserve every factual claim and keep the tone conversational.

[Paste your draft here.]
```

### Manual installation

Clone or download this repository. Create a new `humanize-writing` folder inside your Codex skills directory, and copy these items into it:

```text
humanize-writing/
├── SKILL.md
├── agents/
├── references/
├── LICENSE
└── NOTICE
```

The skills directory is `$CODEX_HOME/skills` when `CODEX_HOME` is set, otherwise `~/.codex/skills`. On Windows, the default is `%USERPROFILE%\.codex\skills`. Preserve the directory structure and review an existing installation before replacing it. The skill becomes available on the next turn after installation.

Other agents that support `SKILL.md` can use the same files in their own skill directories. Invocation syntax and automatic discovery depend on the host. This repository includes Codex UI metadata with automatic discovery enabled; it does not change account settings or global instructions.

## Usage

| Task | Example prompt |
| --- | --- |
| Rewrite a draft | `Use $humanize-writing to revise this email without changing its facts or level of certainty.` |
| Match your voice | `Use $humanize-writing. Treat the first passage as my voice sample and rewrite the second in that voice.` |
| Audit prose | `Use $humanize-writing to audit this report. Give passages, concrete problems, and suggested repairs.` |
| Draft from facts | `Use $humanize-writing to draft a launch update from these confirmed facts, for existing customers.` |
| Edit a file | `Use $humanize-writing to edit the prose in docs/guide.md. Preserve code, commands, frontmatter, and link targets.` |

Provide the intended reader, purpose, length, and a voice sample when they matter. An audit produces findings; a rewrite produces the final prose. Already effective text can remain unchanged.

### Before and after

Synthetic example:

> This isn't just an update; it's a pivotal shift. Our robust export feature lets administrators download invoices as CSV. Let that sink in.

Becomes:

> Administrators can now download invoices as CSV.

A meaningful contrast can remain unchanged:

> The endpoint accepts JSON, not XML. Each request requires a name, an email address, and an account ID.

All three requirements and the format restriction carry information. Removing them would damage the text. More examples are in the [pattern catalog](references/patterns.md#small-examples-of-editorial-judgment).

## Pattern coverage

The [complete catalog](references/patterns.md) preserves all 26 upstream pattern families:

| Area | Patterns |
| --- | --- |
| Rhetorical staging | Unnecessary contrasts, dramatic closers, manufactured profundity, staged openings, imaginary objections |
| Rhythm and syntax | Forced triads, repeated openings, overworked dashes, stacked hedges, mechanical hyphenation, hidden actors |
| Specificity and evidence | Stock vocabulary, inflated significance, vague relationships, unsupported interpretation, sales language, borrowed authority, inflated verbs |
| Presentation | Mechanical bold labels, decorative headings, mismatched typography |
| Draft residue and reader fit | Chatbot wrappers, knowledge disclaimers followed by guesses, repeated headings, document narration, unnecessary background |

Additional checks address citation integrity, identifiers, placeholders, generation artifacts, destination markup, references, provenance, and Wikipedia-specific publication details.

## Editorial approach and limitations

This adaptation makes several deliberate changes to upstream Humanizer: punctuation and vocabulary are judged in context; real uncertainty stays; no personal experience or specific evidence is invented; and intermediate drafts are kept out of the default output. [Source notes](references/sources.md) document these decisions and the reviewed revisions.

Writing patterns and AI-detector scores do not establish authorship. The skill does not certify human origin or promise detector evasion. English examples are not universal rules for other languages. Source checks require actual source access, and a host agent must report when verification is unavailable.

The repository's automated checks validate packaging and metadata. They do not measure writing quality, factual accuracy, detector performance, or behavior across models. Review consequential edits before using them.

## Repository structure

```text
.
├── SKILL.md                 Skill instructions and workflow
├── agents/openai.yaml       Codex display and invocation metadata
├── references/
│   ├── patterns.md          Complete catalog and examples
│   └── sources.md           Provenance and merge decisions
├── scripts/validate.py      Skill and repository validation
├── tests/test_validate.py   Validator regression tests
├── .github/                CI, issue forms, and PR template
├── requirements-dev.txt    Validation dependency only
├── README.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
└── NOTICE
```

## Development and validation

Use Python 3.10 or later. Install the development dependency in a virtual environment:

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python scripts/validate.py
```

Validation checks YAML frontmatter, skill naming, metadata, local Markdown links, unresolved scaffold markers, and required distribution files. Tests cover valid input and rejection of malformed metadata, broken links, and links outside the skill directory. GitHub Actions runs the same commands on pushes and pull requests.

See [CONTRIBUTING.md](CONTRIBUTING.md) to suggest patterns, improve examples, or report a problem. Version history is in [CHANGELOG.md](CHANGELOG.md).

## Credits and license

Maintained in [mohicode7/humanize-writing](https://github.com/mohicode7/humanize-writing).

Adapted from [Humanizer 4.0.0](https://github.com/blader/humanizer) by Siqi Chen and observations by Wikipedia contributors, including WikiProject AI Cleanup. The [source inventory](references/sources.md) records the reviewed snapshot. This is an independent adaptation; no endorsement by the source authors is implied.

The combined prose adaptation is available under **CC BY-SA 4.0**. Adapted Humanizer material retains its **MIT** notice and permissions. Read [LICENSE](LICENSE) and [NOTICE](NOTICE) before redistributing or adapting the material, and preserve the source credits.

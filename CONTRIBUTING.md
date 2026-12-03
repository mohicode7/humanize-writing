# Contributing

Useful contributions improve a reader's experience while preserving the writer's meaning. Open an issue for a proposed pattern or submit a focused pull request for a clear correction.

## Suggest a writing pattern

Include:

1. A short example, using synthetic or openly licensed text.
2. The observable problem and its effect on the reader.
3. A proposed repair that preserves the facts, voice, and uncertainty.
4. A counterexample showing when the same construction should stay.
5. Any relevant genre, language, date, model, or source limitations.

Do not treat one word, punctuation mark, or detector score as proof of authorship. Avoid examples that invent evidence or erase a meaningful distinction to sound smoother. Redact personal and confidential information from all submissions.

## Make a change

- Keep common workflow and judgment rules in `SKILL.md`.
- Put detailed pattern explanations and examples in `references/patterns.md`.
- Record new source revisions and adaptation decisions in `references/sources.md`.
- Keep README claims, metadata, and the changelog consistent with the final behavior.
- Preserve quoted material, source attribution, and applicable license notices.
- Add a regression test when changing validation logic. Documentation-only changes generally need validation, not a new test.

## Validate locally

With Python 3.10 or later and the development dependency installed:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python scripts/validate.py
```

For skill behavior changes, also review a realistic before/after example, a meaningful contrast, a factual statement with a qualifier, and prose that should remain unchanged. Describe what you checked in the pull request. Passing the structural validator alone does not demonstrate editorial quality.

## Report a problem

Use the repository's issue forms. Include the relevant instruction or passage, the host agent if relevant, what happened, and the expected result. A small reproducible example is more useful than a full private document. For a sensitive issue, avoid posting credentials or confidential text; describe a redacted reproduction instead.

## Licensing

By submitting a contribution, you agree to distribute it under the applicable terms in [LICENSE](LICENSE). Clearly identify third-party material, its source, and its license. Keep the existing MIT attribution in [NOTICE](NOTICE) and [LICENSE](LICENSE).

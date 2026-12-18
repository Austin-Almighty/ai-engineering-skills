# Changelog

## 2.0.0

- All five skills can be installed independently. The coordinating audit uses the others when present and identifies missing evidence when working alone.
- Engineering Guardrails adds a Git preflight with protected paths, overlap detection and optional Python import and duplication checks.
- Spec-Driven Development traces decisions through public operations, acceptance tests and reproducible generation.
- Test Integrity adds an isolated single-edit experiment with independent observations and restored controls.
- Verification Loop adds direct command checks, output conditions, optional input hashes and a shared repair budget.
- Engineering Audit separates review depth, rating and evidence strength. It defaults to a static assessment.
- Added a standard-library regression suite, validation notes and design credits.

### Upgrading

If your installed skill folders link to this checkout, review the changes and fast-forward the checkout. For independent copies, back up local edits, compare each folder with its matching directory in `skills/`, then update the complete folder including its tool guides and scripts. The README installer skips existing destinations.

## Original snapshot

Commit `d1bd0ed` introduced five instruction-based skills inspired by Kantan Coding’s video.

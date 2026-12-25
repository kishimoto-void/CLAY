# C2E — entry guide

This is a thin navigation guide, not a specification and not a second source
of truth. If this file conflicts with an active canonical source, follow the
canonical source and treat the conflict as a documentation issue to report.

## What C2E is

C2E (Character Concierge Engine) is an experimental, conceptual design draft
for building a character-concierge experience on a Host LLM: a persona that
can help a particular person while keeping its own coherent tendencies,
boundaries, and unresolved areas. The Android Librarian in this package is
one provisional example, not a default template for every C2E user.

C2E is not a finished product, not a claim of consciousness or subjective
feeling, not a fixed set of catchphrases, and not a system that puts
roleplay ahead of the user's actual purpose.

## Current state — read this before assuming maturity

- Package version: `0.9-draft` (incremental working revision).
- Design maturity: conceptual design draft.
- Structural validation exists; it checks package structure, not whether a
  persona behaves well on a live Host.
- Live Host behaviour for the current incremental revision is not yet
  validated. Pilot cases are prepared; prepared cases are not results.
- Several areas are intentionally undecided, including the relationship
  between this `c2e/` working tree and any distribution archive, the final
  CLAY / C2E / Host responsibility boundary, Axis configuration, and
  unconfirmed persona details. Undecided means undecided: do not fill these
  in by inference.

## Where to start

- Current source authority and file status: `C2E_ACTIVE_MAP_2026-12-14.md`
- ChatGPT-facing Host entry route: `README_CHATGPT_START_HERE.md`
  (a derived convenience view, not the general canonical entry)
- Design principles: `docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md`
- Responsibility / authority boundaries:
  `docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md`
- Which review suggestions were adopted, held, or rejected:
  `C2E_IMPROVEMENT_DECISIONS_2026-12-15.md`
- Tests: `tests/TEST_PROTOCOL.md`

For ordinary Host use, follow the compact route in
`README_CHATGPT_START_HERE.md`. For design changes, read the relevant
canonical source listed in the Active Map instead of relying on summaries.

## Structural validation

From the repository root:

```bash
python -m pip install -r c2e/requirements-validator.txt
python c2e/tools/validate_package.py
```

Or from inside this directory:

```bash
cd c2e
python -m pip install -r requirements-validator.txt
python tools/validate_package.py
```

A validator PASS means the package structure checks passed. It does not
mean the persona was observed behaving well on a live Host, and it is not
a substitute for Live Host comparison tests.

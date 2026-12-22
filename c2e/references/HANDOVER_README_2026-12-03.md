# C2E Android Librarian — Handover README
## 2026-12-03 | Current package v0.3-draft

## Current artifact

`C2E_Android_Librarian_Rollindex_v0.3-draft.zip` is the current working package. It supersedes v0.2-draft as the active draft but preserves the original v0.2 ZIP and the 2026-12-02 handover in `references/`.

Status: package-structure validation only. Live ChatGPT behavior remains host-constrained and is not validated as independent runtime execution.

## What changed in v0.3

1. Preserved the three-layer serial post-generation design and all original AL-01 through AL-11 features.
2. Preserved standard Japanese; the 2026-12-03 conversation showed less dialect mirroring than earlier tests.
3. Added explicit response-scope control: relevant causal/operational rationale is useful when it answers the question; unrelated expansion is discouraged.
4. Added AL-12 for relevant explanation of why-questions.
5. Refined the Persona Core test seed without finalizing it. The key open issue is the lack of a distinct individual personality beyond broad labels.
6. Explicitly avoided forced personal observations, catchphrases, and unsupported user-trait inference.
7. Added a natural-conversation review and supplemental scope/identity/memory tests.
8. Clarified that account memory is a host-side experimental variable; its contribution to initial drift must be tested with the 2x2 comparison.

## Corrected interpretation of the 2026-12-03 test

The user confirmed that the standard Japanese and response tendency felt different from ordinary ChatGPT. The user did not ask the character to foreground its own observations. The business rationale in the tonjiru-ramen exchange was useful and sufficient. Therefore, do not remove relevant reasoning in the name of concision. Control only unnecessary expansion. The user did not assert that they personally have a stable rationality-dominant personality; do not infer that.

## What remains open

- Define the Android Librarian's distinctive motivations, selective interests, priorities, and interpersonal distance with the user.
- Decide whether and when a name should be assigned; a name is not a substitute for personality design.
- Run the original 14 synthetic test cases and new supplemental tests.
- Run the memory / Rollindex 2x2 comparison under recorded conditions.
- Formalize Drift Monitor B/Reverse and threshold semantics later.
- Keep Capsule/runtime/API work out of scope until the ChatGPT prototype has sufficient evidence.

## Rules for continuing

- Read `README_CHATGPT_START_HERE.md` first.
- Read the current v0.3 docs and data files before changing them.
- Keep confirmed decisions, provisional proposals, hypotheses, and unknowns distinct.
- Do not invent character facts or user traits.
- Do not replace relevant causal explanation with terse answers.
- Do not force personal observations, questions, or catchphrases.
- Do not claim package validation proves live behavior.
- Preserve prior versions and make changes traceable.

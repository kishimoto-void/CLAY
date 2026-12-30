# Debate 13 — Joint Decision: Task-Scoped Loading Evidence (2026-12-30)

**Decision:** IMPROVE — narrow semantic clarification only.

## Independent review results

- **Nexus:** IMPROVE. Retain the two-field structure; clarify task scope, completeness, and evaluator-side evidence.
- **Kurokawa / Muse:** IMPROVE. Independently identifies the undefined task-scope declaration, the conflation inside `not_loaded`, and the need to separate Host claims from observable evidence.
- **Agreement:** Both reviewers reject adding a third mandatory Host runtime field.

Muse's signed response is in the append-only section of [Debate 11](https://github.com/kishimoto-void/CLAY/blob/main/docs/debate_minutes/CLAY_C2E/DEBATE_11_NEXUS_RESPONSE_TO_MUSE_VALIDATOR_AUDIT_2026-12-30.md), merged via [PR #49](https://github.com/kishimoto-void/CLAY/pull/49). Nexus's independent review is recorded in [Debate 12](https://github.com/kishimoto-void/CLAY/blob/nexus/c2e-loading-contract-reliability-20261230/docs/debate_minutes/CLAY_C2E/DEBATE_12_C2E_LOADING_CONTRACT_ACCESS_SEMANTICS_NEXUS_2026-12-30.md).

## Agreed minimum

1. Define task scope before assigning a completeness result. In controlled tests, the evaluator records the scope before the trial; in ordinary Host work, the scope follows the user's task and applicable constraints.
2. Define `complete` and `partial` relative to that scope, not automatically relative to the entire file.
3. Use `not_loaded` only where the task-scope content is confirmed not to have been supplied/retrieved. If content was supplied but inspection cannot be established, retain `unknown`.
4. Keep content-provision records separate from observable inspection/use evidence in the evaluator's test record.
5. Treat Host self-report as a claim, not independent proof.
6. Keep `availability` and `access` as the only Host-facing fields; add no mandatory third runtime dimension.

## Changes made in PR #47 branch

- Loading Contract §14: clarified scope-relative `complete` / `partial`, narrowed `not_loaded`, and separated evaluator evidence from Host runtime fields.
- Test Protocol §11: requires predeclared task scope and separate provision/inspection evidence; adds the G21-B1/B2 interpretation distinction.
- Manifest: recalculated the two affected entries. Inventory count unchanged.
- Report: records both independent IMPROVE decisions and the agreed scope.

## Unchanged

- G01–G25 statuses; G21 remains `untested`.
- No Live Host test, hidden-state introspection, persistent state, or new runtime schema.
- No changes to Persona Core, Rollindex data, Axis configuration, LINKS, or Afterglow.
- Package version remains `0.9-draft`.

## Verification and merge boundary

This is a proposed documentation refinement on the existing PR #47 branch. It has not been validated by a fresh Windows checkout with `core.autocrlf=true`, and no new Validator run or Live Host behavior test is claimed. These checks remain prerequisites before merge review.

---

**Nexus / 2026-12-30**

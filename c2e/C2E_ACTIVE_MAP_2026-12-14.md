# C2E Active Map — current source and status index

- Revision date: 2026-12-15 (incremental working revision)
- Package lineage: `C2E_v0.9_Strict_QA` / package version `0.9-draft`
- Purpose: identify current authority and navigation without renaming independent file revisions.
- Status: navigation/index document; it does not replace the contents of the listed sources.

## 1. Package state

| Item | Current state |
|---|---|
| Working baseline | `C2E_v0.9_Strict_QA_Review_Integrated/` |
| Package version | `0.9-draft` (unchanged) |
| Design maturity | Conceptual design draft |
| Structural validation | PASS in the 2026-12-15 incremental working copy; not rerun after the 2026-12-28 documentation-only boundary refinement |
| Live Host behavior | Not yet executed for the 2026-12-15 incremental revision; pilot cases are prepared |
| Independent retest of this incremental revision | Not yet performed; Muse reviewed the 2026-12-14 predecessor |

## 2. Canonical design sources

| Priority | File | Authority / role | Status |
|---:|---|---|---|
| 1 | `docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md` | Overall design principles and non-goals | Active |
| 2 | `docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md` | Generic meaning of responsibility, authority, influence, ownership, handoff, and boundaries | Active; D-2 clarified; §§14–15 add thin optional-analysis boundaries and interpretation safeguards |
| 3 | `docs/C2E_GLOSSARY_AND_TERMINOLOGY_v0.2-draft.md` | Shared terminology | Active |
| 4 | `docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md` | Host loading guidance and practical outer boundaries | Active |
| 5 | `docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md` | Configurable axis concepts and interaction | Active |
| 6 | `docs/ROLLINDEX_LAYERED_SPEC_v0.7-draft.md` | Rollindex expression responsibilities and layers | Active; D-2 mapping clarified |
| 7 | `docs/PERSONA_CORE_DEVELOPMENT_v0.5-draft.md` | Persona Core design guidance | Active |
| 8 | `docs/PERSONALITY_ENGINEERING_OPTICAL_REFLECTION_MODEL_v0.2-draft.md` | Optional explanatory model; non-normative | Reference/appendix within active package |
| 9 | `docs/C2E_D2_DECISION_RECORD_2026-12-14.md` | Decision record for D-2 | Active; `responsibility.declaration` made explicit in working copy |

## 3. Derived Host-use reference

- `docs/C2E_HOST_EXECUTION_BRIEF_v0.1-draft.md` is a compact Android Librarian-specific summary. It is not canonical and must be checked against the source documents when design changes are made.

## 4. Active data and schemas

| Type | File | Notes |
|---|---|---|
| Persona Core Test Seed | `data/Android_Librarian_PersonaCore_TestSeed_v0.6.yaml` | Provisional; `information_status_basis.classification` is reviewer-provisional, not designer-confirmed |
| Rollindex | `data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml` | Active expression-resource data; top-level `responsibility.declaration` is the element-specific canonical statement |
| Axis schema | `schemas/personality_axis_schema_v0.1.json` | Flexible; no universal required field set; suggested labels permit local equivalents |
| Boundary contract schema | `schemas/boundary_contract_record_schema_v0.1.json` | Flexible record schema; no universal required fields |
| Rollindex schema | `schemas/rollindex_structural_schema_v0.8.json` | Structural schema for the active Android Librarian Rollindex instance; not a universal C2E architecture mandate |

## 5. Validation and testing

| Type | File / location | What it does not prove |
|---|---|---|
| Package validator | `tools/validate_package.py` | Applies active Rollindex and Boundary schemas; applies Axis schema when structured Axes exist; checks CLI, fixtures, and manifest inventory. Does not test live Host behavior |
| Existing test protocol | `tests/TEST_PROTOCOL.md` | Defines evaluation and evidence handling |
| Synthetic tests | `tests/*.yaml` | Test structures and scenarios; not live execution |
| Live Host pilot plan | `tests/LIVE_HOST_MINIMAL_TESTS_2026-12-14.md` | Plan only; no results until executed and recorded |
| Validation logs | `VALIDATION_REPORT.txt`, `CHATGPT_STRICT_QA_VALIDATION_2026-12-14.txt`, `REVIEW_INTEGRATION_VALIDATION_2026-12-14.txt`, `REVIEW_INTEGRATION_VALIDATION_2026-12-15.txt` | Structural/synthetic checks only |

## 6. Review decisions and derived references

- `C2E_IMPROVEMENT_DECISIONS_2026-12-15.md` records the status and rationale of Grok/Muse review suggestions.
- `docs/C2E_HOST_EXECUTION_BRIEF_v0.1-draft.md` is a compact derived reference for routine Android Librarian Host use; it is not canonical.
- `../docs/C2E_LINKS_BOUNDARY_EVOLUTION_2026-12-28.md` records the Codex/Muse review trail and staged adoption decisions; it is review provenance, not a replacement for canonical C2E sources.

## 7. Historical and supporting material

- `references/` and `references/v0.8_baseline/` are preserved historical/reference material, not active instructions unless explicitly cited for history.
- Older changelogs, handover notes, review reports, and patch files are historical records.
- `references/GROK_REVIEW_2026-12-14/` preserves the source review package used for this integration; it is evidence/provenance, not an active specification.
- `requirements-validator.txt` lists PyYAML and jsonschema dependencies. `manifest.json` records file sizes and SHA-256 hashes for this package copy; regenerate it after any subsequent edits.

## 8. Versioning note

The package version and individual document/data versions are separate. The package remains `0.9-draft`, while active files retain their own revision identifiers (for example Rollindex `0.8-draft` and Test Seed `0.6-test-seed`). These values are not normalized in this revision. The Active Map identifies authority; filenames alone do not.

## 9. Key distinctions

- Persona Core is not identical to Personality Axis.
- Stable Trait is not identical to Temporary State.
- Memory is not identical to Context Carryover or Afterglow.
- Responsibility is not Authority, Influence, Ownership, or Handoff.
- Generic responsibility semantics are defined in the Boundary Specification; a component's element-specific declaration is identified separately.
- `component_contract` is optional and is not a competing canonical source.
- L3 consistency/constraint validation is not Host Safety.
- Structural PASS is not Live Host behavior PASS.
- Test Seed status labels marked reviewer-provisional are not designer-confirmed decisions.

## 10. Maintenance rule

Update this map when the active source, decision status, or test status changes. Do not use this index to silently settle unresolved design questions or to promote a proposal into a decision.


### 2026-12-28 boundary refinement note

The Boundary Specification now contains:
- Section 14: thin principles for optional analysis support, added in the
  Muse-reviewed PR #33.
- Section 15: safeguards against inferring separate deployment components,
  mechanically exhaustive analysis output, or fixed verification-loop rules.

These additions are conceptual documentation only. The package version
remains `0.9-draft`; the 2026-12-28 documentation refinement has not been
revalidated by the package validator or a Live Host test.

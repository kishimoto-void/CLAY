# Changelog — C2E v0.9-draft
## 2026-12-11

### Added
- Generic Responsibility Contract specification.
- Recommended flexible personality-axis field vocabulary (B approach).
- Information-status vocabulary: intentional_undefined, undecided, missing_input, unsupported, unknown.
- Boundary-contract reference and examples in the active Rollindex data.
- Synthetic boundary contract test suite.
- Personality-axis JSON schema with no mandatory descriptive fields and support for extension/custom fields.

### Changed
- Persona Core and configurable axis model now distinguish Core concepts from configured axes more explicitly.
- Axis fields are recommended, not mandatory; omitted fields are not inferred.
- Optical model now uses reflection/redirection, transmission, and interference as primary working concepts.
- Refraction is described as a form of directional redirection; absorption is exploratory/legacy only.
- Previous mathematical expressions are moved to an optional appendix and explicitly marked unvalidated and non-normative.
- Loading guidance now distinguishes responsibility, authority, influence, ownership, and handoff.
- Boundaries no longer imply a fixed module architecture or execution order.

### Preserved
- No universal axis count or fixed personality taxonomy.
- Persona Core / candidate axis distinction.
- Asymmetry, incompleteness, undefined areas, and unresolved personality tension.
- Afterglow as a non-obligatory hypothesis, not guaranteed memory.
- Host capability, safety, factuality, and user-task boundaries.
- Android Librarian's unfinalized axis status and source history.

### Limitations
- Package validation is structural and synthetic only.
- No live Host behavioral testing or psychological validation is included.
- Formulae are retained for traceability, not approved as a quantitative model.


### ChatGPT-side review refinement (2026-12-11)
- Added non-blocking warning support for explicitly structured component/interface boundary records; sparse but interpretable records remain valid, and no universal required-field set was introduced.
- Added a flexible boundary-contract record schema with no mandatory fields and custom extensions permitted.
- Added explicit selection and provenance guidance for the five information-status labels, including the distinction between designer-owned status and Host evidence limitations.
- Marked the Android Librarian identity status assignments as reviewer-provisional rather than designer-confirmed; unknown capabilities are not treated as unsupported.
- Removed arbitrary numeric field-count thresholds from axis `definition_status` warnings. The validator now flags only a clear contradiction (`detailed` with no descriptive content).
- Added six validator warning fixtures and three boundary review cases (BND-11..13).
- These changes remain structural/documentary. No live Host behavior or runtime enforcement is claimed.


## 2026-12-14 — Review integration (package version remains 0.9-draft)

### Added
- `C2E_ACTIVE_MAP_2026-12-14.md` for active-source navigation and status clarity.
- `docs/C2E_D2_DECISION_RECORD_2026-12-14.md` recording the bounded D-2 decision.
- `tests/LIVE_HOST_MINIMAL_TESTS_2026-12-14.md` with eight corrected Live Host pilot cases.

### Clarified
- The Boundary Specification is the canonical definition of generic responsibility semantics.
- The active Rollindex top-level `responsibility` is the element-specific canonical declaration.
- Nested `component_contract` is an optional bundled description, not a competing semantic owner.
- Reviewer-provisional Seed labels are not designer-confirmed decisions.
- Host capability, tool availability, and account permission are distinct in LT-08.

### Validation / limitations
- The package validator and manifest are rerun for this review-integration copy.
- The Live Host test plan is prepared but has not been executed.
- No behavioral, psychological, cross-Host, or Afterglow-persistence claim is added.


## 2026-12-15 — Incremental review-driven working revision (package version remains 0.9-draft)

### Added
- `docs/C2E_HOST_EXECUTION_BRIEF_v0.1-draft.md` as a compact derived Host-use reference for the Android Librarian example.
- `C2E_IMPROVEMENT_DECISIONS_2026-12-15.md` to separate implemented changes from provisional proposals, held items, and rejected ideas.
- Axis schema/warning fixtures and explicit validator dependency list.

### Changed
- Axis `status` and `definition_status` now accept project-local labels, consistent with the documented flexible field vocabulary.
- D-2 now identifies `responsibility.declaration` as the explicit element-specific canonical statement; nested `component_contract.responsibility` elaborates it.
- Validator now rejects unknown CLI flags, reports malformed JSON cleanly, treats whitespace/false as empty for warning purposes, applies active JSON Schemas to active data, checks key active documents, and detects unlisted or stale manifest entries.
- README provides a minimal routine-loading path while retaining the full canonical source map.
- Corrected duplicate section numbering in the Rollindex Layered Specification.

### Limitations
- Package version remains 0.9-draft. The compact brief has not yet been independently tested for Host naturalness or omission risk.
- Validator PASS confirms static package checks only; it does not prove live personality behavior or cross-Host equivalence.
- L3 risk tiers, Axis observability cues, multi-dimensional provenance notes, and controlled Live Host comparisons remain provisional design directions.


## 2026-12-28 — Thin optional-analysis boundary refinement
(Package version remains `0.9-draft`)

### Clarified
- Added Section 15 to the Generic Responsibility Contract to distinguish
  conceptual responsibility separation from software/product deployment
  topology.
- Clarified that optional analysis output should be proportionate to the task
  and surface decision-relevant evidence distinctions without requiring a
  complete ledger or fixed output schema on every turn.
- Kept exploratory architecture labels as candidates rather than mandatory
  C2E components.
- Kept Open-loop / Closed-loop triggers and completion criteria outside the
  generic C2E contract until representative failures and Host-only baselines
  justify further rules.

### Not changed
- No mandatory analysis dependency, module inventory, API, schema, data
  model, persistence mechanism, Runtime, Rollindex, or Persona Core data.
- No resolution of the in-repository LINKS / external Lynx naming and
  source-of-truth question.
- No resolution of the Persona Core / Capsule relationship or canonical
  long-term User Context ownership.
- No package version increase.

### Validation / limitations
- Documentation-only change; the package manifest entries were recalculated
  for the changed in-package documents.
- The package validator was not run for this revision. No structural PASS is
  claimed for this update.
- No Live Host behavior, psychological validity, or cross-Host equivalence
  is claimed.

# C2E v0.9-draft — ChatGPT-side supplementary review

Date: 2026-12-11
Base: MUSE-patched v0.9-draft
Output: ChatGPT-reviewed copy (separate from both original v0.9 and MUSE-patched copy)

## Changes applied

1. **Boundary-contract warning layer**
   - Added non-blocking warnings for explicitly structured contract records that have no substantive fields, no purpose/responsibility statement, or unknown/custom field names.
   - Sparse records with a clear purpose or responsibility remain accepted.
   - Package-level contract references and indexes are excluded from record-level checking.
   - Added an open JSON Schema with no required fields and `additionalProperties: true`.
   - Added a CLI smoke check: `python tools/validate_package.py --check-boundary-json '<JSON>'`.

2. **Information-status selection and provenance**
   - Clarified when to use `intentional_undefined`, `undecided`, `missing_input`, `unsupported`, and `unknown`.
   - Identified the information owner/designer as the authority for deliberate design-status labels.
   - A Host may report its own `unknown` or evidenced `unsupported` limitation, but must not silently relabel an owner-declared status.
   - Kept MUSE's current Test Seed assignments but marked them reviewer-provisional, not designer-confirmed.

3. **Axis warning thresholds**
   - Removed heuristic field-count thresholds for `sparse`, `partial`, and `detailed`.
   - `definition_status` is qualitative and designer-authored. The validator warns only for the clear contradiction `detailed` with no descriptive axis content.

4. **Tests and docs**
   - Added six synthetic validator warning fixtures.
   - Added BND-11..13 to the generic boundary review suite.
   - Updated TEST_PROTOCOL, README, CHANGELOG, and Japanese change summary.

## Verification scope

Structural verification includes YAML/JSON parsing, package validator execution, warning fixture outcomes, CLI smoke tests, manifest SHA-256/size checks, and ZIP integrity. It does not run a live LLM or prove behavior across multiple turns/Hosts. The active Rollindex now contains one explicit structured contract record nested under its existing `responsibility` section. The scanner checks that record without treating the package-level `boundary_contract` block as a component contract. This is one documented responsibility example, not a required module architecture.

## Remaining caveats

- The warning function can only recognize structured record containers with documented keys. Free prose remains valid and is not machine-graded.
- The identity status labels remain provisional and require designer confirmation if they will drive later behavior.
- The six warning fixtures validate the checker, not the Host's conversational compliance.
- BND-11..13 are synthetic review cases and have not been run against a live Host.

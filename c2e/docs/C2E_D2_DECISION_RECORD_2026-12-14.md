# D-2 Decision Record — responsibility and component_contract

- Decision date: 2026-12-14
- Status: provisionally refined in the 2026-12-15 incremental working revision; retain for review
- Scope: generic terminology and the active Android Librarian Rollindex record
- Package lineage: C2E v0.9-draft

## Decision

The relationship is clarified in three levels rather than treating every `responsibility` occurrence as the same record:

1. **Generic concept definition:** `docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md` is the canonical definition of responsibility and its distinction from authority, influence, ownership, and handoff.
2. **Element-specific declaration:** for the active Android Librarian Rollindex, the top-level `responsibility.declaration` field is the canonical element-specific statement. The surrounding `responsibility` block contains its purpose, exclusions, dependencies, and principle.
3. **Optional bundled format:** `component_contract` is an optional way to collect responsibility, authority, boundary, handoff, dependencies, and related details. It is not a competing semantic owner and is not mandatory.

Within the active Rollindex, `component_contract.responsibility` is subordinate to and elaborates `responsibility.declaration`. If the two appear inconsistent, the discrepancy must be surfaced. Do not silently rewrite either field or infer a reconciliation. The top-level declaration remains the canonical element-specific statement for this Rollindex.

## Rationale

- Preserves the Boundary Specification as the canonical source for generic concepts.
- Removes ambiguity about which declaration governs the current Rollindex element.
- Keeps `component_contract` available as a useful optional grouping without turning it into a required architecture.
- Maintains the B-approach design preference: optional fields, custom forms, and sparse records remain permitted.

## Changes applied

- Added the clarification to the Boundary Specification.
- Added the Rollindex-specific mapping to the Rollindex Layered Specification.
- Added an explicit `responsibility.declaration` field to the active Rollindex YAML; the nested `component_contract.responsibility` remains an optional elaboration.
- Did not change the Rollindex schema, require `component_contract`, or normalize every responsibility field across historical files.

## Non-goals and limitations

- This is not a claim that every similarly named field in every historical or reference document is a canonical record.
- This does not establish a fixed component/module architecture or execution order.
- This does not prove that every Host will interpret the relationship identically; Live Host behavior remains to be observed.
- Historical files remain historical and are not rewritten by this decision.


## 2026-12-15 refinement note

The Muse review correctly observed that the earlier top-level block had a `purpose` and a long `principle`, but no single field explicitly named as the responsibility statement. To reduce interpretation burden without making `component_contract` mandatory, the working copy now identifies `responsibility.declaration` as the element-specific canonical statement. This is a structural clarification, not a change to the generic Boundary model.

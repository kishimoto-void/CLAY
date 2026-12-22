# C2E Incremental Improvement Decisions
## 2026-12-15 | Working revision based on Grok + Muse reviews and ChatGPT analysis

**Package lineage:** C2E v0.9-draft  
**Status:** Incremental working revision; no major package-version claim.  
**Decision rule:** adopt a change when it improves clarity, consistency, or testability without contradicting the core design. Mark promising but unverified changes as **provisional**. A provisional item is not a validated fact or a permanent design rule.

## 1. Adopted in this working revision

| Item | Action | Reason / boundary |
|---|---|---|
| Host execution mini-brief (Muse P-01) | Added `docs/C2E_HOST_EXECUTION_BRIEF_v0.1-draft.md` | Reduces routine Host loading burden. It is a derived quick-reference, not a second source of truth; canonical documents remain authoritative. Its usefulness and omission risk still require Live Host evaluation. |
| Validator CLI errors | Added `argparse`; unknown flags and invalid command shapes now return a clear CLI error. Malformed JSON is reported without a traceback. | A validator should fail visibly on invalid invocation rather than silently running a different check. |
| Empty-value handling | Whitespace-only strings, `false`, and containers containing only empty values no longer count as substantive descriptions. | This matches the intended warning semantics and avoids false-filled records. Numeric zero remains a valid supplied value. |
| Required active files | Validator now requires Active Map, Strict QA Roadmap, D-2 record, and Live Host pilot plan. | These files are part of the current review-integrated package's navigation and decision trail. |
| Manifest completeness | Validator checks both missing listed files and unlisted package files, as well as the recorded file count. | A valid hash list should describe the complete current package inventory, excluding the manifest itself. |
| Actual schema application | Validator applies the Rollindex Schema to active Rollindex data and the Boundary Schema to the active `component_contract`; it applies the Axis Schema to structured Axis records when present and to explicit fixtures. | Schema existence/sanity is not the same as data validation. This still does not validate behavior. |
| Axis local labels | Removed closed enums from Axis `status` and `definition_status`; documented suggested values and permitted local equivalents. | The previous schema contradicted the documented B-style flexibility. |
| D-2 clarity | Added `responsibility.declaration` as the active Rollindex's explicit element-specific responsibility statement. The surrounding block keeps purpose, exclusions, dependencies, and principle; nested `component_contract.responsibility` elaborates it. | Resolves the ambiguity identified in Muse S-05 without making `component_contract` mandatory or changing the generic Boundary model. |
| Static fixtures | Added Axis schema/warning fixtures and Boundary whitespace/false-value fixtures. | Makes the corrected assumptions executable at the package-validation level. |
| Distribution hygiene | Removed generated `__pycache__` bytecode from the working package. | Bytecode is not source-of-truth project material and should not be shipped as an active artifact. Historical reference ZIPs remain preserved for now. |

## 2. Provisional design directions — recorded, not yet normative

| Item | Provisional position | What must be tested or decided before promotion |
|---|---|---|
| L3 risk tiers (Muse P-07) | Always protect factual integrity, explicit constraints, authority/permission, and task scope. Apply personality-consistency and expression checks selectively when relevant. Do not smooth unresolved tension merely to make the output uniform. | Compare naturalness, error rate, over-caution, and task completion across baseline and tiered instruction conditions. Then revise the Boundary/Loading/Rollindex documents together. |
| Axis observability cues (Muse P-03) | For an Axis that is actually configured, optional support/counter-cues and boundary notes may improve distinguishability. Keep these recommended and qualitative; do not require a formal cue set. | No Android Librarian Axis is configured yet. First select one candidate explicitly, then compare behavior with and without the optional cue notes. |
| Important-field provenance (Muse P-05) | For consequential unresolved facts only, an optional compact record may identify owner, basis, confidence/status, scope, and next decision owner. Do not impose a global multi-dimensional status schema. | Test whether it reduces unsupported completion without increasing routine meta-explanation or documentation burden. |
| Rollindex scope (Muse P-04) | Review whether non-expression responsibilities should remain in the current Rollindex YAML or be referenced from canonical design documents. Do not split modules merely for architectural neatness. | Map each current Rollindex section to its user-visible effect, owner, and need at runtime. Remove/relocate only where duplication or Host load is demonstrably reduced. |
| Live Host methodology (Muse P-09) | Separate prompt, expected criteria, and evaluator rubric; include Host-only baseline, compact-brief condition, full-package condition, isolated conversation context, repeated trials, and independent evaluation where feasible. | Run a controlled pilot. A single Host reading both the expected behavior and its own answer is an observation, not independent proof. |
| Action authority (Muse P-06) | When an integration actually enables consequential external actions, capture grantor, scope, confirmation conditions, expiry/revocation, stop conditions, and handoff evidence as optional contract details. Do not turn C2E into a general tool-permission engine. | Decide the C2E/Host/plugin boundary first. Host platform permission and safety remain superior regardless of C2E records. |
| Distribution/archive split (Muse P-12) | Keep a complete historical archive for provenance, but create a lighter Host-facing distribution that excludes old nested ZIPs and other archival material. | Define which files are needed for active use and independent review. No historical sources should be deleted or silently demoted. |
| Concept canonicalization (Muse P-02) | Use the Concept Registry to clarify overlapping Persona Core concepts and aliases; do not merge concepts merely because their expressions overlap. | Compare definitions, causal role, and observable distinction before selecting a canonical location or alias. |

## 3. Held for later evidence or boundary clarification

| Item | Current treatment | Reason |
|---|---|---|
| Afterglow as a separately operating mechanism (Muse P-10) | Retain as a clearly labeled hypothesis; no operational persistence claim. | Current Host behavior cannot establish a distinct mechanism apart from context carryover, memory, or ordinary conversational priming. |
| User Tailoring contract (Muse P-11) | Defer. | Clarify division of responsibility with CLAY before adding a second user-modeling or preference-management layer. |
| Configured Axis count and numeric weights | Do not set. | The current character's formal Axis set is explicitly unfinalized; no evidence supports a universal count or weights. |
| Mandatory Axis completeness or score | Do not add. | Conflicts with optionality and risks turning qualitative personality design into a misleading completeness score. |
| Forced phrase rotation/frequency targets | Do not add. | Could create mechanical expression and does not follow from the goal of natural character behavior. |
| Treating structural PASS or one Live PASS as behavioral proof | Reject. | Package integrity, a single Host observation, and repeatable natural behavior are different evidence classes. |

## 4. Evidence boundaries

- The Muse report is reviewer evidence, not automatically verified truth. Its reported CLI and validator defects have been addressed in this working copy and locally retested; other qualitative claims remain hypotheses until tested.
- Grok's earlier suggestions remain review input, not an authority source.
- Structural validation does not prove personality validity, psychological validity, cross-Host equivalence, or persistent state.
- The Host Execution Brief is a derived summary. If it becomes stale, canonical sources win and the brief must be updated.

## 5. Immediate next sequence

1. Validate this package and exercise CLI failure cases.
2. Have Muse or another independent Host evaluate the compact brief under an isolated conversation, without reading the expected outcomes first.
3. Run baseline / brief / full-package comparisons and repeat selected Live tests.
4. Only then decide whether to promote L3 risk tiers, optional Axis cues, and provenance records into the canonical specifications.
5. After these are stable, simplify Rollindex scope and produce a separate lightweight distribution.

This plan is intentionally incremental. A proposal may be revised or retired when evidence shows that it adds complexity without useful behavior.

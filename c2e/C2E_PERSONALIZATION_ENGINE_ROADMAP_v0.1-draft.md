# C2E Personalization Engine — Development Roadmap
## v0.1-draft | 2026-12-25

**Status:** Proposed roadmap for an optional future capability. No implementation or behavioral validation is claimed.  
**Design source:** `docs/C2E_PERSONALIZATION_ENGINE_DESIGN_v0.1-draft.md`  
**Skeleton reference (non-normative):** `C2E_PERSONALIZATION_ENGINE_THREE_THEORY_SKELETON_v0.2-draft_MUSE_2026-12-26.md` — failure-first ordering proposed in Debate 03; not an adopted specification.  
**Scope:** Mathematical clarification, interface design, prototype, Host integration, and adoption decision.

---

## Guiding principles

1. Preserve the distinction between Bayesian probability, fuzzy membership, and Dempster–Shafer evidence support.
2. Separate Host semantic interpretation from reproducible calculations and evidence bookkeeping.
3. Keep canonical User Context under Host ownership; do not create a parallel persistent user profile.
4. Begin with small experiments. Do not freeze a universal schema or create software modules before their responsibilities are demonstrated.
5. Treat test results as evidence about the tested Host and configuration, not as proof of universal behavior.

## Phase 0 — Design review and theoretical clarification

**Goal:** Confirm that the proposal is mathematically coherent and compatible with existing C2E boundaries.

**Work**
- Review the scope and terminology of the three theories.
- Define what each approach receives and returns.
- Specify the distinction between hypotheses, observations, temporary context, and evidence assessments.
- Identify assumptions behind priors, likelihoods, fuzzy membership functions, D-S frames, source reliability, and evidence independence.
- Review privacy, consent, persistence, and Host ownership.
- Ask an independent reviewer to identify conceptual overlap, mathematical misuse, and hidden architectural assumptions.

**Exit criteria**
- No theory is described as a substitute for another.
- The proposal distinguishes mathematical properties from project-specific operating policies.
- Open questions remain explicitly recorded rather than guessed.
- The project owner decides whether the design is ready for interface work.

## Phase 1 — Minimal data contract and interface

**Goal:** Define the smallest useful handoff between Host and engine.

**Work**
- Draft an evidence-candidate record with source, timestamp, scope, original observation, interpretation, and dependency/provenance references.
- Define optional hypothesis identifiers and the conditions under which an observation may update them.
- Define a temporary-context input and output for fuzzy assessment.
- Define D-S frame and mass-assignment representations, including explicit handling of uncommitted mass and conflict.
- Define an engine response that returns assessments, provenance, unresolved issues, and optional User Context update proposals.
- Specify that the Host controls all persistence and final conversational action.
- Keep fields optional where a use case does not need them.

**Exit criteria**
- A Host can submit an observation without asserting that its interpretation is true.
- The engine can return uncertainty and source lineage without a single forced confidence score.
- No interface implies that the engine owns or silently writes User Context.
- A minimal schema can represent missing, unknown, conflicting, and intentionally undefined information.

## Phase 2 — Isolated theory prototypes

**Goal:** Verify each calculation independently before combining them. Begin only for a failure that remains after a Host-only baseline and a qualitative evidence ledger have been compared; adopting no theory is a valid outcome.

**Work**
- Implement a small Bayesian updater for a limited set of explicitly defined hypothesis types.
- Implement fuzzy membership functions for a small number of observable, turn-scoped conversational states.
- Implement D-S evidence assignment and combination for a clearly defined hypothesis frame, with documented assumptions and conflict handling.
- Create deterministic synthetic fixtures, including correlated evidence and contradictory observations.
- Compare expected mathematical results with actual outputs.
- Keep the prototypes independent so that a defect in one theory is not hidden by another.

**Exit criteria**
- Each prototype has positive, negative, boundary, and malformed-input tests.
- Numerical outputs are reproducible.
- Bayesian, fuzzy, and D-S values remain separately typed and labelled.
- No prototype claims to infer hidden psychological states.

## Phase 3 — Hybrid engine integration

**Goal:** Connect the theory-specific processes through a narrow, inspectable interface.

**Work**
- Connect Host-produced evidence candidates to the engine.
- Add provenance and evidence-dependency checks.
- Allow only relevant theory processes to run for a given input.
- Return structured assessments and update proposals to the Host.
- Add explicit behavior for missing inputs, unsupported operations, conflicts, and engine failure.
- Keep persistence and conversational decisions at the Host.
- Evaluate whether the engine is best represented as one library, several components, or a Host-delegated responsibility.

**Exit criteria**
- End-to-end synthetic cases produce traceable outputs.
- The Host can ignore an assessment that is irrelevant to the current request.
- The engine does not mutate Persona Core, Rollindex, or canonical User Context.
- Optional capability absence degrades safely.

## Phase 4 — Controlled Host pilot

**Goal:** Determine whether the hybrid design improves real concierge behavior over a Host-only baseline.

**Initial scenarios**
- A user with a long-term preference asks for an exception today.
- One-time behavior differs from a recurring tendency.
- The same evidence is repeated in different wording.
- Two preferences apply under different conditions.
- Evidence does not justify choosing one interpretation.
- The user corrects an assumption.
- Current context suggests a concise or low-demand interaction.
- The user declines to answer a personalization question.

**Method**
- Compare Host-only behavior against Host plus the Personalization Engine.
- Keep prompts, user inputs, and available context as constant as practical.
- Record the exact Host/model version, engine version, configuration, evidence records, outputs, and evaluator notes.
- Repeat selected cases across sessions.
- Record regressions and over-questioning as well as improvements.
- Separate Host-dependent issues, engine defects, and gaps in persona operationalization.

**Exit criteria**
- Results are reproducible enough to support a reasoned decision.
- Any improvement claim is bounded to the tested conditions.
- Unrun cases remain explicitly untested.
- The pilot demonstrates that personalization does not override explicit current instructions or user autonomy.

## Phase 5 — Adoption, simplification, or removal

**Goal:** Decide whether the capability deserves a place in the C2E architecture.

**Work**
- Review observed benefit, mathematical soundness, implementation cost, explainability, and maintenance burden.
- Identify responsibilities that are better left to the Host.
- Remove calculations or schemas that do not improve observable behavior.
- Decide which parts should remain optional.
- If adopted, prepare the canonical specification, versioned schemas, implementation plan, and active-map updates.
- Update package inventory and validation materials after any package changes.

**Exit criteria**
- A decision record explains keep / revise / defer / remove for each major part.
- No proposal becomes a mandatory C2E requirement by implication.
- Package status and claims match the evidence actually collected.

## Suggested initial implementation boundary

Do not begin by writing a large integrated engine.

The smallest useful progression is:
1. A few manually constructed evidence records.
2. Three independent calculation prototypes.
3. One small integration adapter.
4. A Host-only versus Host-plus-engine comparison.
5. A decision about whether continued implementation is justified.

The first test target should be a neutral preference example, not a sensitive health or psychological inference scenario.

## Current status

| Area | Status |
|---|---|
| Conceptual role and boundaries | Proposed in the design document |
| Mathematical interface | Not yet specified |
| Data schema | Not yet specified |
| Theory prototypes | Not started |
| Integrated engine | Not started |
| Live Host pilot | Not started |
| Adoption decision | Not made |

## Non-goals for this roadmap

- No change to the current C2E v0.9-draft package's canonical specifications.
- No automatic modification of Persona Core or Rollindex.
- No independent persistent User Context store.
- No automatic psychological, medical, or personality diagnosis.
- No numeric personalization score combining all three theories.
- No claim of cross-Host equivalence.

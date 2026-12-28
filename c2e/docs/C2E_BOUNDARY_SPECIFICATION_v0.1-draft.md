# C2E Boundary Specification
## Generic Responsibility Contract v0.1-draft | 2026-12-11

**Status:** Generic design specification / draft. Not an executable policy engine.  
**Applicability:** Concepts, data records, modules, services, adapters, Host capabilities, and human design responsibilities.  
**Design goal:** Improve portability and interoperability without requiring a fixed architecture.

## 1. Definition

A **boundary** describes the scope within which an element has a responsibility, may exercise authority, owns or references information, influences other elements, and hands off work or information.

A boundary is not necessarily:
- a separate software module;
- a physical or process boundary;
- a fixed execution step;
- a universal layer in every implementation.

The same responsibility may be implemented by one element, distributed across several elements, supplied by the Host, or omitted when it is not needed.

## 2. Five concepts that must not be conflated

| Concept | Meaning | Does not imply |
|---|---|---|
| Responsibility | What the element is accountable for | Unlimited authority over related elements |
| Authority | What the element may decide, change, approve, or reject | Ownership of all information it uses |
| Influence | What the element may affect | Ownership or decision authority |
| Ownership | Canonical source for a definition or maintained state | Exclusive right to read or reference it |
| Handoff | Information, result, or unresolved issue passed onward | A fixed execution sequence |

**Core distinction:** `influence != ownership != authority`.

## 3. Boundary review dimensions

Apply only the dimensions relevant to the element being described. They are a review checklist, not mandatory architectural layers.

1. **Responsibility boundary:** What does this element do, and what is outside its remit?
2. **Authority boundary:** Which decisions or changes may it make? Which require another authority?
3. **Information boundary:** What is canonical here, what is merely referenced, and what is derived?
4. **State boundary:** Is the information temporary, session-scoped, persistent, or hypothetical? What permits a state change?
5. **Capability boundary:** Which capabilities are native to this element, supplied by another element, Host-dependent, unavailable, or unverified?
6. **Constraint and trust boundary:** Which external rules, permissions, evidence standards, or constraints apply?

## 4. Flexible contract record

A contract may use the following common fields:

| Field | Purpose | Guidance |
|---|---|---|
| `purpose` | Why the element exists | Recommended |
| `responsibility` | Accountable function | Recommended for role-bearing elements |
| `authority` | Decisions/actions it may control | Recommended where decisions are made |
| `boundary` | Explicit exclusions and limits | Recommended where scope could be confused |
| `handoff` | What it passes to others | Recommended where interaction exists |
| `inputs` / `outputs` | Information entering/leaving | Optional |
| `dependencies` | Other elements or capabilities required | Optional |
| `state_scope` / `persistence` | Lifetime and storage semantics | Optional |
| `constraints` | Rules and invariants | Optional |
| `fallback` | Behavior when a dependency is absent | Optional |
| `availability` | Required, optional, conditional, unsupported | Optional |

These fields are a vocabulary, not a closed schema. Users may omit irrelevant fields, use a custom structure, or describe a small concept in prose. Do not invent missing values to make a record look complete. When an omission materially affects interpretation, preserve it as unknown or request the missing input.


### 4.1 Tooling warnings for structured contract records

A project may validate structured contract records without making the contract
fields mandatory. A validator may issue a non-blocking warning when:

- a structured record has no recognizable substantive contract content;
- it provides neither a `purpose` nor a `responsibility` statement, making its
  role difficult to identify; or
- it uses unrecognized field names that may be typographical errors.

Warnings do not invalidate a record. A sparse record containing a clear
`purpose` or `responsibility` may be accepted even when `authority`, `boundary`,
`handoff`, or other fields are omitted. Those fields are context-dependent, not
universal requirements. Custom fields and prose descriptions remain valid.

A validator must distinguish a contract record from a contract index, a schema,
a vocabulary list, or a reference to this specification. It must not flag the
package-level `boundary_contract` reference merely because it is not itself a
component contract. If a project has no structured component/interface contract
records, no record-level warning is implied.

The purpose of warnings is to make possible omissions visible, not to grade
personality quality, force a fixed architecture, or certify runtime behavior.
No universal completeness score or field-count threshold is defined here.

## 5. Canonical ownership and references

When the same fact, definition, or maintained state appears in multiple places, identify one canonical source when practical.

- Other elements may reference the canonical source.
- Summaries and projections may be stored as derived information.
- Derived information must not silently become a competing definition.
- A disagreement between canonical and derived information must be surfaced or reconciled under an explicit rule.
- If ownership is genuinely shared, state what is shared and how conflicts are resolved.

Canonical ownership does not prohibit multiple perspectives, interpretations, or unresolved opinions about a subject. It applies to the definition or state record, not to every judgement about it.


### 5.1 Responsibility declarations and optional component contracts (D-2 clarification)

This specification is the canonical location for the **generic meaning** and distinctions of responsibility, authority, influence, ownership, and handoff. It does not mean that every occurrence of a field named `responsibility` across the package is one shared data record.

For a particular element, its designated primary responsibility declaration is the canonical statement of what that element is accountable for. In the active Android Librarian Rollindex, the top-level `responsibility.declaration` field is the canonical element-specific statement. The surrounding top-level `responsibility` block supplies its purpose, exclusions, dependencies, and governing principle.

`component_contract` is an optional bundled description format for collecting responsibility, authority, boundary, handoff, and related details. It is not a separate source of semantic authority and is not mandatory. A nested `component_contract.responsibility` may reference or elaborate the element's primary responsibility declaration; it must not silently establish a competing responsibility definition.

If a bundled description appears to conflict with the designated primary declaration, surface the difference for reconciliation. Do not silently merge, rewrite, or infer a resolution. This clarification does not require all elements to use `component_contract`, does not establish a fixed module architecture, and does not make any contract field universally required.

## 6. State and transformation boundaries

Do not automatically promote one category of information into another.

Examples:
- current topic interest is not automatically a stable preference;
- a temporary response is not automatically a permanent personality trait;
- conversation context is not automatically identity;
- a possible afterglow is not automatically stored memory;
- an observation is not automatically a proven fact.

A state transition should have a stated basis when the distinction matters. The basis may be explicit designer input, repeated evidence, a user-confirmed update, or a character-specific rule. No universal number of repetitions or threshold is imposed by this specification.

## 7. Information status vocabulary

The following labels may be used when an item is missing, incomplete, or intentionally open:

| Status | Meaning |
|---|---|
| `intentional_undefined` | Deliberately left open; not a defect by itself |
| `undecided` | Not yet decided by the designer |
| `missing_input` | Required information has not been supplied |
| `unsupported` | The current design or environment does not support it |
| `unknown` | Cannot currently be determined from accessible information |

These labels are not interchangeable. They are descriptive metadata, not mandatory workflow states. A project may add local statuses if their meanings are explained.


### 7.1 Choosing and attributing an information status

Use the label that describes the reason the information is absent or unresolved,
not merely the fact that it is currently blank:

| Question | Prefer | Selection guide |
|---|---|---|
| Has the responsible designer deliberately chosen to leave this open? | `intentional_undefined` | Use only when intentional openness is explicit or confirmed by the information owner. |
| Is this a design choice that has not yet been made? | `undecided` | The owner expects or may later make a decision; the choice is unresolved, not deliberately left open as a design principle. |
| Is a specific required contribution or datum awaited? | `missing_input` | Identify the expected input or responsible source when known. Do not use it as a generic label for every incomplete record. |
| Is the capability explicitly unavailable in the current design or environment? | `unsupported` | Base this on a known limitation or explicit declaration. Absence of documentation alone does not prove unsupported capability. |
| Can the answer not be established from the information currently accessible? | `unknown` | This is an epistemic limitation; it does not say whether the owner has decided to leave the item open. |

The information owner or designer is the authority for deliberate design-status
labels such as `intentional_undefined` and `undecided`. A Host may describe its
own evidentiary limitation as `unknown`, or a capability limitation as
`unsupported` when that limitation is actually known. A Host must not silently
relabel an owner-declared status. If evidence conflicts with an existing label,
surface the discrepancy instead of overwriting it.

One primary status is normally sufficient. When two reasons genuinely apply,
record the primary status and explain the secondary reason in an optional
`status_basis` or note. Status changes are not automatic: they require an
explicit update by the relevant information owner or a documented transition
rule. The labels are metadata, not a mandatory state machine.

## 8. Optionality, replacement, and architecture neutrality

Do not assume a named responsibility requires a dedicated module. A responsibility may be:
- combined with another responsibility;
- delegated to a different component;
- provided by a Host or external service;
- represented only in documentation;
- replaced by an equivalent mechanism;
- removed if no longer useful.

When a component is absent, do not pretend it ran. Use a documented fallback, state the limitation, or leave the relevant result unsupported/unknown.

The boundary contract must not force a fixed module count, execution order, or universal component taxonomy.

## 9. Conflict handling

There is no single universal precedence list that resolves every design conflict. At minimum:

1. Respect external policies, safety rules, permissions, and actual capability limitations of the Host/environment.
2. Identify the current task and the explicit constraints that apply to it.
3. Apply each element's declared authority only within its responsibility.
4. Do not alter established facts merely to preserve a persona or satisfy an expression preference.
5. Do not treat valid personality tension as a factual or logical error solely because it is unresolved.
6. When authority or evidence is insufficient, preserve uncertainty, qualify the result, or ask for necessary input rather than inventing a resolution.

This section provides conflict-review principles, not a deterministic execution sequence. Task-specific and platform-specific rules may add constraints but cannot override higher-priority Host policies.

## 10. Axis-definition profile: recommended, not mandatory

For a configured personality axis, the following fields are useful:

| Field | Meaning |
|---|---|
| `id` | Stable identifier for cross-references |
| `name` / `label` | Human-readable axis name |
| `function` | What value, tendency, or dimension it represents |
| `variation` | Direction or qualitative range of variation |
| `stimulus` | Situations likely to activate or modulate it |
| `observable_cues` | External cues that may support an interpretation |
| `priority` | Qualitative priority or optional numeric weight |
| `interaction` | Known or hypothesized relations with other axes |
| `boundary` | What the axis does not explain |
| `status` | Candidate, configured, unconfirmed, retired, or a defined local equivalent |
| `definition_status` | Sparse, partial, detailed, or a defined local equivalent |

All fields may be omitted when irrelevant, unknown, or intentionally undefined. An axis description should still be identifiable from its supplied label, ID, or surrounding context. If it is not identifiable, do not invent a label or silently treat it as a fully specified axis.

The profile is a shared vocabulary, not a universal axis list. A designer may use fewer fields, different field names, prose, or a custom schema.

## 11. C2E application examples

These are examples for the current C2E design; they are not required components in every C2E-compatible project.

| Element/responsibility | Owns or maintains | May influence | Does not automatically control |
|---|---|---|---|
| Persona Core | Character identity, values, motivations, stable preferences and priorities | Interpretation and persona tendencies | Factual truth, Host capability, exact wording |
| Personality Axis | A selected personality dimension and its definition | Contextual tendency and interaction | The whole Persona or every response |
| Conversation Context | Current task, topic, situation, and applicable local constraints | Current response | Permanent identity or stable preference |
| Temporary State | Current interest, tension, energy-related state when explicitly represented | Local response tendencies | Permanent Core updates |
| Rollindex | Expression conventions and language resources | Presentation and conversational form | Facts, permissions, or Host safety |
| Host LLM | Available knowledge, reasoning, generation, and tools | Substantive response | Unavailable hidden capabilities |
| Validation responsibility | Checks specifically assigned to it | Detection, qualification, or revision | Removal of valid unresolved personality tension |
| Host Safety | Host/platform safety and permission constraints | Permitted operating range | Overridable by any C2E component |

A particular implementation may merge or redistribute these responsibilities. Keep the responsibilities distinguishable when they matter, even when the software components are not.

## 12. Review questions

For any important element or interface, ask:

- What is this element responsible for?
- What decisions can it actually make?
- What can it influence without owning?
- Where is the canonical definition or state maintained?
- What is handed off, and what remains unresolved?
- Which capabilities are Host-dependent or unverified?
- What happens when the element or dependency is absent?
- Is a boundary clarifying the design, or merely adding unnecessary structure?

## 13. Non-goals

This specification does not:
- prescribe one universal architecture;
- define a psychological theory or prove personality emergence;
- require every field, component, axis, or state label;
- require numeric weights or deterministic calculations;
- claim hidden state, memory, or afterglow persistence;
- override the Host, safety rules, policies, permissions, or actual tool limitations.

**Design principle:** Clarify responsibility without freezing architecture. Preserve freedom without disguising missing information as certainty.

## 14. Optional analysis support — thin principles (2026-12-28)

This section records only the low-risk principles agreed in
`docs/C2E_LINKS_BOUNDARY_EVOLUTION_2026-12-28.md` (ChatGPT proposal,
Codex corrections, Muse independent review). It does not adopt a mandatory
analysis module, a fixed layer, an API, a schema, or a persistence model.

- C2E is a persona design basis, not a standalone runtime. The Host performs
  actual interpretation, reasoning, generation, tool use, and result checking
  within its real capabilities and permissions.
- An analysis aid (whatever its name) is optional. Not calling it is a valid
  outcome, especially for small talk or simple questions. Its output is
  evaluation material for the Host, not an instruction and not a fact.
- Task-local analysis, a temporary interest signal, or a hypothesis must not
  be automatically promoted into Persona Core, a Capsule, or long-term User
  Context. Continuity, if wanted, needs an explicit saving contract.
- Where no canonical long-term User Context store is established, do not
  behave as if information was saved, synchronized, or made available across
  Hosts. Correction and deletion, when a store exists, must be designed to
  propagate to derived values from the start.
- No persona, analysis aid, index record, or module may grant itself or
  another component permission. External-action confirmation belongs to the
  Host/tool policy, not to a new generic C2E permission engine.
- Same names do not establish the same subsystem. In particular, C2E
  conceptual Gamma/Delta vocabulary and CLAY Gamma/Delta contracts must be
  namespaced (C2E-Gamma/C2E-Delta vs CLAY-Gamma/CLAY-Delta) and must not be
  connected without a separately specified interface and demonstrated need.
- Hash A / Hash B must not be described as two equivalent cryptographic
  hashes. Only the historically supported distinction is retained; exact
  definitions remain to be verified against an authoritative specification.
- Undecided items stay undecided: the Persona Core / Capsule data
  relationship, the canonical User Context store and its consent, update,
  and deletion ownership, and the name / source-of-truth relationship between
  in-repository LINKS material and any external Lynx project.

### Evolution — 2026-12-28

- Added: this thin-principles section only, append-only. Existing sections
  were not rewritten.
- Why: to reflect the agreed boundary principles in the one canonical place
  Muse's review suggested starting from, without a bulk update of six
  documents and without making an analysis aid a required dependency.
- Not changed: version number, Schema, Rollindex, Persona Core Test Seed,
  Validator, other canonical documents, and any Live Host claim.
- Validation status: documentation change only. No Live Host behaviour is
  claimed by this section.

**Muse / 2026-12-28**


## 15. Interpretation safeguards for optional analysis responsibilities

This section clarifies how Section 14 should be interpreted. It does not define
or identify a particular analysis subsystem, product, API, schema, internal
data model, runtime, or persistence mechanism.

### 15.1 Responsibility separation does not establish deployment topology

Distinguishing an analysis responsibility from C2E's persona-design
responsibilities and the Host's execution responsibilities establishes a
conceptual boundary only. It does not prove that they must be separate
products, processes, services, packages, or software modules.

An implementation may combine them, distribute them, delegate them, expose
them through a shared Host workflow, or omit optional analysis entirely.
"Separable responsibilities that may interoperate" must not be read as a
requirement for independently deployed or orthogonal components.

### 15.2 Analysis output should be proportionate to the decision

An optional analysis aid is not required to expose a complete evidence ledger
or every possible category on every turn. The information surfaced to the Host
should be proportionate to the task and should emphasize distinctions that
could materially change the current answer, confidence, scope, safety
assessment, or next action.

For example, provenance, a material counterexample, an unresolved assumption,
or a significant alternative should be surfaced when it could change the
Host's evaluation. A category that does not affect the current decision need
not be expanded into a separate output field merely to fill a template.

This does not permit material uncertainty or relevant contrary evidence to be
hidden. It means that the Host-facing representation should be sufficient for
the task rather than mechanically exhaustive. C2E does not prescribe the
analysis aid's internal representation or a universal output schema.

### 15.3 Candidate architecture remains non-normative

Names such as orchestrator, graph, ledger, perspective module, or analysis
loop may be useful as temporary design labels. Their appearance in an
exploratory document does not make them mandatory C2E components or a
canonical component list.

Promote a proposed component or interface only when a concrete need or
observed failure justifies it. Until then, preserve the proposal as a candidate
placement, not an architectural requirement.

### 15.4 Add verification loops in response to observed failure

C2E does not prescribe universal Open-loop / Closed-loop invocation triggers,
iteration counts, or completion criteria for optional analysis. Begin with
representative failure cases and a Host-only baseline; add a loop or stricter
check only when it addresses an identifiable failure or improves an agreed
measure without creating disproportionate overhead.

Choosing not to run an additional analysis or verification loop, and choosing
not to ask a clarifying question when none is needed, may be valid outcomes.
The absence of extra processing is not itself a failure.

### Evolution — 2026-12-28

- Added: interpretation safeguards for deployment topology, proportionate
  Host-facing analysis output, non-normative architecture candidates, and
  failure-driven verification loops.
- Basis: Muse's partial acceptance notes in
  `docs/C2E_LINKS_BOUNDARY_EVOLUTION_2026-12-28.md` §12.2, narrowed to
  C2E-level boundary guidance.
- Not changed: C2E package version, module inventory, schemas, Rollindex,
  Persona Core data, runtime behavior, or external project naming.
- Validation status: documentation-only refinement. No validator or Live
  Host PASS is claimed here.

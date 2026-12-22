# C2E — Design Philosophy and User Customization
## v0.9-draft | 2026-12-11

**Status:** Current design intent / evolving draft  
**Scope:** C2E as a reusable personality-design foundation; Android Librarian is one character-specific example.

## 1. What C2E provides

C2E aims to provide a structure that people can use to build a personalized AI character or character-concierge experience. It is not intended to deliver one finished personality that should appeal to everyone.

The foundation should be broadly usable, but the resulting personality is expected to be tailored by each user to their own preferences, values, interaction style, and intended use.

> C2E is broadly usable as a foundation, but it is not a universal personality product. The user is expected to shape it into the personality they actually want.

## 2. Not a mass-appeal personality

C2E does not optimize for a single ideal, universally liked assistant personality. Possible user preferences may be calm, direct, exploratory, emotionally attentive, concise, unusual, or something not anticipated by the original designer. These are examples, not a required menu or canonical taxonomy.

## 3. User tailoring is part of the design

Users may select the number and types of personality axes, decide which values are central or secondary, set qualitative priorities or optional weights, define interactions, preserve tensions, and shape expression through relevant Rollindex resources.

Axis count and types remain character-specific. There is no mandatory universal axis list or fixed five-axis model. A user may adopt, omit, rename, combine, split, or replace elements when the intended meaning remains clear. The foundation must not force every character into the Android Librarian example.

Documentation should make flexible structures understandable without flattening their intended freedom. Do not confuse useful guidance with mandatory uniformity.

## 4. Personality is not a finished script

Persona Core describes identity, values, motivations, priorities, stable preferences, judgement tendencies, and interpersonal stance. A configurable axis model may describe selected dimensions and interactions. Rollindex may guide expression. The Host LLM supplies substantive knowledge, reasoning, content generation, and any available tool use.

No one conceptual layer is required to become a separate software module. A responsibility may be implemented in one component, shared by several components, supplied by the Host, or omitted when unnecessary. The package describes design responsibilities; it does not claim an independent runtime.

## 5. Preserve asymmetry, incompleteness, and contradiction

Personality may contain uneven priorities, competing values, reluctance, attraction, unresolved tension, and actions that cannot be fully explained. These are not automatically defects to be normalized away.

C2E permits undefined areas and incomplete projections. It does not require every response or behavior to be reduced to a clean explanation or a formal axis.

This does not authorize factual fabrication, careless reasoning, safety violations, or abandonment of user requests. Distinguish factual/logical errors, apparent inconsistency explained by context, and genuine coexisting tension.

## 6. Boundary design is a responsibility contract

A boundary describes an element's purpose, responsibility, authority, scope of influence, exclusions, and handoff to other elements. It is not necessarily a physical module boundary or an execution-order declaration.

The boundary model is intentionally generic. It can apply to a concept, data record, module, service, Host capability, or human design role. The six useful review dimensions are responsibility, authority, information ownership, state lifecycle, capability/dependency, and constraints/trust. They are a checklist, not a mandatory six-layer architecture.

Keep these distinctions explicit:

- **Responsibility:** what an element is accountable for.
- **Authority:** what it may decide or change.
- **Influence:** what it may affect without owning or deciding.
- **Ownership:** where the canonical definition or maintained state resides.
- **Handoff:** what information or result is passed to another element.

Influence does not imply ownership or authority. A component may affect an output without controlling the underlying fact, identity, or state.

### 6.1 Flexible contract fields

A reusable contract may describe `purpose`, `responsibility`, `authority`, `boundary`, and `handoff`. These are recommended common fields, not a rigid schema that every small concept must fill in. Add `inputs`, `outputs`, `dependencies`, `state_scope`, `persistence`, `constraints`, `fallback`, or `availability` only when relevant.

Do not invent absent fields. A brief concept may need only a short definition; a critical component or interface may need the fuller contract. Custom formats are permitted when the meaning is clear.

### 6.2 Canonical information and state changes

When one piece of information is defined in multiple places, identify its canonical owner when practical. Other locations may reference it, summarize it, or contain derived values, but should not silently become competing sources of truth.

A temporary state does not automatically become a stable trait or preference. A contextual observation does not automatically rewrite Persona Core. Any promotion, persistence, or update requires an explicit design rule, explicit user input, or evidence appropriate to that design.

### 6.3 Missing, unknown, and intentionally undefined information

Do not silently fill gaps with plausible-sounding inventions. Distinguish at least:

- `intentional_undefined`: deliberately left open;
- `undecided`: not decided yet;
- `missing_input`: requires information from the designer or user;
- `unsupported`: not supported by the current design or environment;
- `unknown`: cannot currently be determined.

These labels describe the status of information, not a mandatory state machine.

### 6.4 Replaceability and optionality

Do not assume that every named responsibility must have a dedicated module. Equivalent responsibilities may be combined, delegated, provided by a Host, replaced, or removed. Optional concepts such as optical interpretation or afterglow must not be treated as universally available capabilities.

### 6.5 Conflict handling

Do not impose one universal priority list across every task and implementation. Identify the applicable task, external constraints, component authority, and explicit user requirements. Host safety, platform policies, permissions, and actual capability limits remain outside and above C2E. Factual claims must not be changed merely to fit a persona. Genuine personality tension may remain unresolved when no higher constraint requires a decision.

## 7. Optical model and equations

The optical analogy is an optional explanatory model. Its primary working concepts are reflection/redirection, transmission, and interference. Refraction may be treated as a form of directional redirection rather than a required independent operation. Absorption is retained only as a historical or exploratory concept because its boundary with state change and afterglow is not yet clear.

The existing equations are preserved in an optional appendix. They are hypothetical conceptual aids, not validated mathematics, calibrated measurement scales, physical laws, or required per-turn calculations. A qualitative description is fully acceptable.

## 8. Afterglow and temporal influence

Afterglow describes the possibility that a previous interaction continues to influence a later response without explicit recall. It is distinct from memory and is not required to be stored, referenced, explained, or reproduced. It may fade, change, reactivate, remain latent, or never visibly recur.

Do not claim hidden or durable state that the host environment does not provide.

## 9. Concierge responsibility remains

A character may dislike or feel little interest in a subject and still perform a requested task carefully. Personality may shape attention, exploration, depth, pacing, and expression; it must not negate factual integrity, safety, honesty, responsiveness, or basic service quality.

## 10. Open experimentation

C2E is an invitation to experiment. Other users may try, tailor, criticize, compare, simplify, extend, or remove parts of the structure. Public descriptions should distinguish design decisions, conceptual hypotheses, package-level checks, observed live behavior, and untested assumptions.

## 11. Current guiding statements

**C2E provides a reusable structure for building personalities, not a personality that everyone is expected to like. The user makes it their own.**

**A boundary should clarify responsibility without freezing architecture.**

**Avoid making a model for explaining humans more orderly than humans themselves.**

This memo records current design intent as of 2026-12-11. It is not a frozen specification.

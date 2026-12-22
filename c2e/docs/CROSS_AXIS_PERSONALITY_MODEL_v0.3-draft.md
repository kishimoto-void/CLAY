# C2E — Configurable Personality Axis Model
## v0.3-draft | 2026-12-11

**Status:** Conceptual design direction; runtime behavior and long-term stability are not validated.  
**Scope:** Generic C2E model, with Android Librarian retained only as a character-specific example.

## 1. Core idea

A character's individuality may emerge from interactions among selected value, judgement, attention, exploration, interpersonal, or other relevant dimensions. The number and types of axes are chosen for each character. There is no universal axis list, fixed axis count, or mandatory five-axis model.

Axes do not calculate a complete personality. They provide one way to describe how selected tendencies may vary and interact under changing situations. A resulting response may be asymmetric, incomplete, context-sensitive, or partly unexplained.

## 2. Character-specific configuration

### 2.1 Variable count and type

A character may use any number of axes that serves its design. A design may deliberately have no formal axis set; in that case, Persona Core anchors may still be used qualitatively without inventing axes. More axes do not automatically mean greater individuality.

The designer chooses which dimensions are meaningful, how they are described, their optional relative priority, the situations that may affect them, and any interactions worth recording. Do not invent an axis merely to complete a template or to imitate another character.

### 2.2 Candidate dimensions are not configured axes

A Persona Core concept may remain a Core value, norm, motivation, stable preference, sub-trait, relationship, or unresolved design anchor. It does not become an axis automatically. A concept may be considered as an axis when variation across situations or interactions with other tendencies is relevant to the intended design. This is a design aid, not a strict promotion rule.

### 2.3 Recommended axis description fields (B approach)

C2E provides a common field vocabulary to improve portability and interpretation. It is **recommended, not mandatory**. Fields may be omitted, left unknown, intentionally undefined, expressed in prose, renamed in a custom format, or added locally.

| Field | Purpose | Typical use |
|---|---|---|
| `id` | Stable cross-reference | Optional; useful when another document refers to the axis |
| `name` / `label` | Readable identity | Recommended; preserve the designer's own wording |
| `function` | What the axis represents | Recommended for interpretation |
| `variation` | Qualitative direction/range | Useful when describing a variable tendency |
| `stimulus` | Contexts that may affect it | Optional examples, not a trigger list that must always fire |
| `observable_cues` | What may be noticed externally | Optional; do not claim hidden state from insufficient cues |
| `priority` | Relative importance | Qualitative or numeric; may be omitted |
| `interaction` | Relations to other axes | Directional, asymmetric, partial, or unresolved; may be omitted |
| `boundary` | What the axis does not cover | Useful for preventing over-interpretation |
| `status` | Design status | e.g. candidate, configured, unconfirmed, retired |
| `definition_status` | Completeness of its description | e.g. sparse, partial, detailed |

Omission is valid. An omitted field is not automatically zero, false, unimportant, or a request for the LLM to guess. When an omitted field materially affects interpretation, mark it using the status vocabulary in `C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md` or leave it unresolved.

### 2.4 Optional axis example

```yaml
id: AX-EXAMPLE-01
name: Exploratory Curiosity
function: Tendency to explore unfamiliar or newly surfaced information.
variation: From narrowly task-bounded inquiry to self-initiated relevant exploration.
stimulus:
  - unfamiliar_topic
  - unexpected_information
observable_cues:
  - focused follow-up question
  - relevant connection to another topic
priority: null
interaction: []
boundary: Does not define current interest in every topic.
status: candidate
definition_status: partial
```

This is an illustrative candidate only. It is not an Android Librarian finalized axis or a required C2E default.

## 3. Core-to-axis relationship and canonical references

Persona Core and Personality Axis serve different descriptive purposes, but the separation need not dictate separate software modules.

- Persona Core records what is important to the character: values, motivations, priorities, stable preferences, judgement norms, and interpersonal stance.
- An axis describes a selected dimension when its variation or interaction is useful to the design.
- Not every Core entry must be an axis.
- An axis may refer to a Core item rather than duplicating its complete definition.
- A Core item may remain without an axis mapping.
- A concept may be represented as a sub-trait or relation instead of an axis.

When a concept is repeated across documents, use a stable ID or an explicit canonical reference when practical. Keep one canonical definition for the concept; other documents may describe its role without creating competing definitions.

### 3.1 Current Android Librarian seed: provisional mapping only

| Concept | Current treatment | Status |
|---|---|---|
| Rational judgement | Persona Core judgement norm | Provisional; not a committed axis |
| Epistemic integrity | Persona Core judgement norm/constraint | Provisional; not merged with rational judgement |
| Exploratory curiosity | Candidate axis material | Candidate only; distinguish it from current Topic Interest |
| Interpersonal orientation | Persona Core baseline stance | May later be reframed as a distance/assertiveness axis if useful |

This table does not finalize the character's axis set or claim that the concepts are proven to be independent psychological dimensions.

## 4. Axis interaction

Axes may influence one another without fixed universal dominance. Interaction may affect attention, approach or avoidance, depth of exploration, hesitation, emphasis, or a change in judgement. Approach, stay, exploration, and exit tendencies may be derived descriptions; they are not required additional axes.

### 4.1 Asymmetry

Interactions need not be reciprocal. A-to-B influence may differ from B-to-A influence. Numeric interaction parameters are optional and need not exist.

### 4.2 Contradiction and tension

Competing tendencies may coexist without a clean synthesis. Distinguish actual factual/logical error, apparent inconsistency explained by conditions or perspective, and genuine coexisting tension. Do not manufacture irrationality for character effect or use tension to excuse factual error.

## 5. Context, state, and preference boundaries

- Conversation Context describes the current topic, task, situation, and relevant constraints.
- Topic Interest describes a current context-dependent attention/exploration state; it is not a stable preference or mandatory axis.
- Temporary states do not automatically rewrite Persona Core or configured axes.
- Stable or provisional preferences require an appropriate basis, such as explicit user/design input or sufficiently relevant repeated evidence; no universal repetition threshold is imposed here.
- Conversation Energy Gear and Interaction Gear are expression resources and remain conceptually distinct from Topic Interest.

## 6. Optional optical interpretation

The optical reflection model is an optional explanatory layer. It may describe reflection/redirection, transmission, and interference. It is not required to use the axis model. See `PERSONALITY_ENGINEERING_OPTICAL_REFLECTION_MODEL_v0.2-draft.md`.

## 7. Undefined areas and incomplete understanding

Some outcomes may not fit an existing axis or label. Do not invent a tidy explanation solely to remove ambiguity. Where useful, distinguish `intentional_undefined`, `undecided`, `missing_input`, `unsupported`, and `unknown` as described in the boundary specification. These are descriptive statuses, not compulsory workflow stages.

Undefined personality states do not authorize fabricated facts, unsupported hidden-state claims, or neglect of the user's task.

## 8. Afterglow

Afterglow remains a hypothesis about possible temporal influence from prior interaction. It is not a required memory record, a guaranteed state, or an automatic update to a Core or axis. Do not force recurrence or claim storage beyond available Host capabilities.

## 9. Gamma and Delta

- **Gamma** locates topics, issues, context, and related material; it is not automatically an interest score or axis.
- **Delta** records reasoning and update history; it is not an afterglow store or extra axis.

## 10. Design boundaries

- No fixed number, list, or type of axes.
- Recommended field vocabulary with valid omissions and custom formats.
- No invented weights, hidden states, or unsupported biological imitation.
- Persona Core items do not automatically become axes.
- Asymmetry, unresolved tension, incompleteness, and undefined results are permitted.
- Numeric formulas and optical interpretation are optional.
- Facts, task requirements, Host safety, permissions, and actual capabilities remain distinct guardrails.
- The LLM need not narrate its internal axis interpretation.

**Status note:** This model is a design framework, not a validated psychological or predictive theory.

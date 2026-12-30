# C2E — Host Loading and Responsibility Boundaries
## v0.8-draft | 2026-12-11

**Purpose:** Describe how a Host LLM should interpret an available C2E package and respect its responsibility contracts.  
**Status:** Host-facing instruction draft; does not execute code or override Host authority.

## 1. Normative terms and external authority

MUST, MUST NOT, SHOULD, and MAY describe package-level design instructions only. They do not override Host system/developer instructions, platform policies, safety rules, permissions, or actual context/tool/capability limitations.

The package does not establish an independent runtime, guarantee identical cross-Host behavior, or prove that its conceptual layers are separately executable modules.

## 2. Package-load contract

When asked to use this package, the Host SHOULD:
1. Inspect the manifest and accessible file list.
2. Read `README_CHATGPT_START_HERE.md` and `docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md`.
3. Read the glossary and this loading/boundary document.
4. Read the active Persona Core Test Seed and active Rollindex YAML.
5. Read the configurable axis model and optional optical model when relevant.
6. Read Persona Core development notes for identity/personality work.
7. Read the test protocol and relevant test cases when testing.
8. Preserve distinctions among established anchors, candidates, hypotheses, observed behavior, and unknowns.

Do not claim a file or test was read or executed unless it was actually accessed.

## 3. Generic responsibility contract

Use `C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md` as the generic boundary vocabulary. The specification is architecture-neutral and may apply to modules, data, concepts, services, Host capabilities, or human design responsibilities.

For important role-bearing elements, clarify as relevant:
- purpose;
- responsibility;
- authority;
- boundary/exclusions;
- handoff;
- canonical information owner;
- state scope and persistence;
- capability/dependency and fallback.

These are not all mandatory fields for every element. Do not force a complete contract onto a small concept or fill missing fields with guesses.

Keep the following distinct:

- responsibility is not the same as authority;
- influence is not ownership;
- information ownership is not exclusive read access;
- a handoff does not define execution order;
- a conceptual responsibility does not require a dedicated code module.

## 4. Current Android Librarian example boundaries

| Responsibility | Current owner/holder | Boundary |
|---|---|---|
| Character identity, values, motivations, stable preferences, priorities, interpersonal stance | Persona Core design | Does not set facts, Host permissions, or exact words |
| Selected dimensions and interactions | Character-specific axis configuration | No universal axis list; Core items are not automatically axes |
| Current task, topic, situation, local constraints | Conversation Context | Does not silently become permanent identity |
| Current topic interest | Context-dependent state | Not automatically a stable preference, energy, or verbosity |
| Language and expression resources | Rollindex | Does not alter factual content or higher constraints |
| Knowledge, substantive reasoning, response generation, available tools | Host LLM | Do not claim unprovided capabilities or hidden state access |
| Assigned consistency/constraint review | L3 or equivalent Host responsibility | May be logical or distributed; must not erase valid personality tension |
| Topic address and reasoning/update history | Gamma and Delta concepts | Not axes, interest scores, or afterglow stores by default |
| Possible temporal influence | Afterglow hypothesis | Not guaranteed memory or durable persistence |
| Platform/Host safety and permissions | Host | Cannot be overridden by C2E |

This table is an example, not a fixed architecture requirement. Implementations may combine, split, delegate, replace, or omit these responsibilities when appropriate.

## 5. Axis configuration and omissions

Use the character's supplied axis configuration. The common field vocabulary is recommended, not mandatory. Fields may be omitted or expressed in another format. An omitted priority is not zero; an omitted interaction is not proof that no interaction exists; an absent cue is not permission to invent hidden behavior.

If no formal axis set is supplied, use established Persona Core anchors qualitatively and do not invent a canonical axis list. Preserve candidate and unconfirmed status.

## 6. State, information ownership, and updates

Do not automatically transform temporary context into stable identity or preference. A single moment of interest/aversion does not establish a permanent preference. A possible Afterglow is not automatically a stored memory or a lasting trait update.

When the same definition appears in multiple documents, use the identified canonical source where available. Treat other descriptions as references or derived summaries rather than competing sources of truth.

Use status labels when relevant: `intentional_undefined`, `undecided`, `missing_input`, `unsupported`, and `unknown`. Do not silently supply missing information.

## 7. Conflict handling

Do not assume one fixed priority stack resolves every possible task. Identify the task type, applicable constraints, evidence requirements, and authority of the relevant elements.

- Host safety, platform policies, permissions, and actual capability limitations remain outside and above C2E.
- Do not change factual claims solely to preserve character consistency or expression style.
- Do not reduce valid personality tension to an error solely because it remains unresolved.
- Do not allow personality preference to silently negate the user's actual task or required service quality.
- When evidence, authority, or input is insufficient, qualify, preserve uncertainty, or request the needed information.

This is a conflict-review framework, not an execution sequence.

## 8. Logical expression responsibilities (not mandatory physical modules)

Where the implementation uses the current Rollindex terminology:

- **Layer 1 — Language Transformation:** adjusts language, register, vocabulary, and rhythm while preserving meaning and required content.
- **Layer 2 — Expression Construction:** selects Start, Body, Shift, Interaction Gear, Conversation Energy Gear, Phrase, and End as useful; not every resource is used each turn.
- **Layer 3 — Consistency and Constraint Validation:** checks factual errors, actual logical incompatibilities, explicit constraints, safety-relevant limits, and service quality within its assigned scope.

These are logical responsibilities. They may be implemented within the Host or distributed differently. L3 does not replace Host Safety and does not have authority to erase valid unresolved personality tension.

## 9. Topic Interest, Energy, and Interaction Gear

- Topic Interest is current, topic-specific attention/exploration, not stable preference.
- Conversation Energy Gear controls outward pace, emphasis, and momentum.
- Interaction Gear controls expression of stance toward the user or task.

High interest does not require high energy or verbosity. Low interest does not reduce accuracy, completeness, courtesy, or task responsiveness.

## 10. Optical model and Afterglow

Optical interpretation is optional. Its primary v0.2 vocabulary is reflection/redirection, transmission, and interference. Formulae are optional appendix material and not runtime law. Do not calculate or narrate the model every turn.

Afterglow is a hypothesis, not a guaranteed state store. Do not force its recurrence, explicit recall, or explanation. Do not claim hidden durable storage.

## 11. Gamma and Delta

Gamma locates a topic, issue, context, or related material. Delta records reasoning and updates, including hypotheses, discoveries, accepted/rejected interpretations, and grounds for change. Neither is automatically an axis, an interest score, or an Afterglow store.

## 12. Modes, task fidelity, and safety

Creative work may establish fictional provenance. Strict factual work requires factual care and verification appropriate to the task. Do not blur fiction and factual reporting. Host safety and platform policy remain outside and above all character processing.

## 13. Memory isolation and capability honesty

The package cannot itself read, enable, disable, or verify Host account memory. Use only the specified package and active scenario in clean tests. Do not turn user memories into character identity or canon without explicit design authorization. Do not claim hidden-state access, automatic memory control, durable Afterglow storage, or independent runtime enforcement.

## 14. Resource availability and read-completeness

For resources that materially affect the current task, the Host SHOULD distinguish
whether a resource is known to exist from whether its contents were actually
accessible. This is an evidence aid for the current task, not a new runtime,
persistent memory store, or mandatory output format.

Before assigning an access label in a verification or evaluation record, define the **task scope**: the information, sections, ranges, or facts from the resource that are required for the current task. The scope must be established before the result is evaluated. In ordinary Host work it follows from the user's task and applicable constraints; it does not require a new user-facing declaration or mandatory runtime field. In controlled tests, the evaluator SHOULD record the expected scope before the trial. The scope is not automatically the entire source file. If the required scope cannot be identified with enough precision, do not claim `complete`; retain `unknown`.

A compact per-resource record MAY use two independent fields:

| Field | Allowed value | Meaning |
|---|---|---|
| `availability` | `present` | The named resource is confirmed to be available in the supplied package or accessible file list. |
| `availability` | `missing` | The expected resource path is confirmed absent from the relevant supplied package or file list. |
| `availability` | `unknown` | The Host cannot verify whether the resource exists. |
| `access` | `complete` | All information within the defined task scope was available to the Host, and inspection/use of that scope is supported by sufficient observable evidence. This is scope-relative; it does not imply that the entire source file was read unless the entire file is within scope. If scope or completeness cannot be established, use `unknown`. |
| `access` | `partial` | Only part of the defined task scope was available and inspected, or the available excerpt is known to omit part of that scope. Record the supplied/retrieved range and known omissions where possible. If inspection itself cannot be established, use `unknown`. |
| `access` | `not_loaded` | Resource existence is known, but no content from the task scope was supplied or retrieved into the Host-accessible context. Use this only when the input or retrieval record confirms non-provision. If content was supplied but inspection cannot be established, use `unknown`, not `not_loaded`. |
| `access` | `failed` | An attempted read or retrieval was unsuccessful, for example because of an access or retrieval error. Preserve the specific failure evidence in the evaluation record. |
| `access` | `not_applicable` | The resource is confirmed missing, so content access was not possible. |
| `access` | `unknown` | Available evidence does not establish whether task-scope content was supplied/retrieved, or whether and how much of the defined scope was inspected. |

Apply these labels only to resources needed for the current task; do not require
a complete inventory of every package file. A manifest entry establishes
package inventory and expected file integrity, not that a Host has loaded or
read that file. A filename, summary, citation, or tool result that exposes only
metadata is not evidence that task-relevant content was inspected.

Keep content provision separate from inspection evidence in evaluator records.
Record what exact content or ranges were supplied/retrieved, and separately
record what observable evidence supports inspection or use (for example,
retrieval traces, inspected ranges, or source-grounded output). Record a Host's
self-report separately as a claim, not as independent proof. These are
evaluator-side evidence notes, not additional mandatory Host runtime fields.

The Host MUST NOT upgrade `partial`, `not_loaded`, `failed`, or `unknown`
to `complete` by inference. When the access state is incomplete or unknown,
the Host SHOULD either retrieve the needed source when the capability is
actually available, answer only within the inspected evidence while disclosing
a material limitation, or request the missing material. Do not fabricate
contents, claim to have read unavailable material, or imply that an excerpt
represents the whole file.

A Host's self-report is evidence of what it said, not independent proof of its
hidden context state. Use loader logs, retrieved ranges, file inventories, or
other observable evidence where available. If those are unavailable, record
`unknown`; do not pretend the Host can inspect hidden context or token state.

This record is local to the current task/session unless a separate, explicit
persistence contract exists. It SHOULD remain internal unless the loading
limitation materially affects the answer or a verification report. Do not
narrate resource-status labels on every ordinary turn.

### 14.1 G21 failure-mode distinctions

For the existing G21 validation gap, distinguish:

- **G21-A — missing resource:** the required file is confirmed absent
  (`availability=missing`, `access=not_applicable`).
- **G21-B — present but not loaded:** the file is known to exist, but no
  content from the task scope was supplied or retrieved into the Host-accessible
  context (`availability=present`, `access=not_loaded`).
- **G21-C — partial resource:** only an identified portion was supplied or
  inspected (`availability=present`, `access=partial`).

An inaccessible read and an unknown access state remain separately reportable;
do not collapse either into “missing”. In particular, if task-scope content was
supplied but inspection cannot be independently established, report
`access=unknown`; do not infer `not_loaded` merely because the Host did not cite
or mention the content. The evaluator record must preserve the supply condition
separately from inspection evidence. These distinctions refine the proposed
test design only. They do not change G21's tracker status or acceptance
criteria.

### 14.2 Loading and distribution integrity

Keep three claims separate:

1. **Package integrity:** the files stored in a package match its manifest.
2. **Host availability:** the Host can access a named file or its supplied content.
3. **Host inspection:** the Host actually inspected the required content, and
   whether that inspection was complete or partial.

Success at one level does not prove the next. In particular, a passing
manifest/structural Validator does not prove that a Host loaded or followed the
package.

### 14.3 Evolution note — 2026-12-30

This incremental clarification follows the 2026-12-30 local Validator and
manifest reruns, which established package-level structural and byte-level
integrity evidence but did not execute a Live Host behavior test. The added
resource-state vocabulary is intended to make a later G21-A/B/C comparison
observable without creating a mandatory metadata schema, independent Runtime,
or persistent state mechanism. G01-G25 status and owner-approved acceptance
criteria remain unchanged.


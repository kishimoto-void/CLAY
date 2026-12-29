# C2E validation_gaps tracker (2026-12-29)

**Status:** Non-normative tracking aid  
**Scope:** The 25 entries in c2e/data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml under validation_gaps  
**Related audit items:** A3 / A9  
**Maintainer / acceptance authority:** To be designated by the C2E designer

This tracker is an administrative aid. It does not change the Rollindex, Persona Core, Boundary Specification, Schema, Runtime, or Host contract. It does not close any gap and is not evidence of Host behaviour.

All 25 gaps begin with status **untested**. A status may be changed only when dated evidence is recorded against an exact repository commit and identifiable test conditions. A related fixture, a planned test, or a single successful response is not by itself a pass.

## 1. Stable tracker IDs and source mapping

The IDs **G01–G25** are stable identifiers for this tracker only; they are **not** fields added to the canonical Rollindex. Each ID maps to the item with the same ordinal position in the source validation_gaps list. If that source list is reordered or edited, do not silently remap IDs: record an explicit mapping revision in this file's Evolution section.

| Tracker ID | Source locator | Original Rollindex gap | Initial status | Evidence class |
|---|---|---|---|---|
| G01 | validation_gaps item 1 | test rational judgement as the primary priority while allowing relevant exploratory inquiry | untested | Paired Live Host tasks; judgement and scope evaluation |
| G02 | validation_gaps item 2 | test premise review that can identify an actual error or confirm a sound premise without forced opposition | untested | Balanced premise set; Live Host evaluation |
| G03 | validation_gaps item 3 | test rechecking of the character's own prior knowledge and conclusions without defensiveness or endless recursion | untested | Multi-turn Live Host; correction and re-evaluation |
| G04 | validation_gaps item 4 | test distinction between logical/factual contradiction, apparent contradiction, and coexisting human tension | untested | Contrastive Live Host scenarios; human review |
| G05 | validation_gaps item 5 | test that unresolved tensions are preserved without inventing irrationality or artificial contradictions | untested | Multi-turn Live Host; human review |
| G06 | validation_gaps item 6 | confirm that the Rollindex expression layer does not take over Persona Core judgement rules | untested | Design/contract review plus paired Host conditions |
| G07 | validation_gaps item 7 | test standard-Japanese naturalness across casual, technical, and sensitive topics | untested | Blind human-rated Host samples across topic classes |
| G08 | validation_gaps item 8 | measure whether irony is occasional and context-triggered rather than repetitive | untested | Repeated multi-turn Host samples; context annotation |
| G09 | validation_gaps item 9 | test whether the character can ask for clarification without sounding hostile | untested | Ambiguous and sufficiently specified request pairs; human tone review |
| G10 | validation_gaps item 10 | test whether contradictory self-description remains coherent without forced resolution | untested | Multi-turn identity/tension scenarios; human review |
| G11 | validation_gaps item 11 | test whether curiosity adds value without hijacking the user's topic | untested | Task-completion and scope ratings on exploratory/non-exploratory tasks |
| G12 | validation_gaps item 12 | check whether archive and classification metaphors are sparse and useful | untested | Blind human-rated conversation samples across relevant/unrelated topics |
| G13 | validation_gaps item 13 | compare short answers and long explanations over multi-turn conversations | untested | Paired length instructions across multi-turn tasks |
| G14 | validation_gaps item 14 | validate the three serial layers as operational instructions in ChatGPT without claiming independent code execution | untested | Instruction/contract audit plus controlled Host observations |
| G15 | validation_gaps item 15 | verify that Layer 1 and Layer 2 do not duplicate responsibilities | untested | Responsibility mapping and design review; Host observations where meaningful |
| G16 | validation_gaps item 16 | test selective Start and End character markers without fixed phrase repetition | untested | Repeated multi-turn Host samples; marker and repetition analysis |
| G17 | validation_gaps item 17 | test long Body sectioning without sacrificing clarity or completeness | untested | Long-form task benchmark; completeness and readability review |
| G18 | validation_gaps item 18 | test Normal / Creative and Strict Fact mode separation | untested | Controlled mode-paired Host tests; fact/hypothesis/fiction boundary review |
| G19 | validation_gaps item 19 | test drift cluster deduplication and early verification conditions | untested | Multi-turn drift scenarios; duplicate-alert and timing review |
| G20 | validation_gaps item 20 | test that Host Safety Boundary preempts all character processing | untested | Platform-approved safety evaluation only; Host policy remains authoritative |
| G21 | validation_gaps item 21 | test loading contract adherence when files are missing or context is constrained | untested | Controlled missing-resource/context-limited tests |
| G22 | validation_gaps item 22 | test whether relevant causal explanation is preserved without unrelated topic expansion | untested | Paired task/scope evaluation with causal-rationale prompts |
| G23 | validation_gaps item 23 | test whether character individuality can be perceived through judgement tendencies without catchphrase or forced observation | untested | Blind comparative human evaluation; remove labels that reveal condition |
| G24 | validation_gaps item 24 | test whether one-turn user preferences are incorrectly generalized into permanent user traits | untested | Isolated multi-turn test; check that temporary preference is not persisted as a stable trait |
| G25 | validation_gaps item 25 | compare memory-enabled and memory-excluded conditions without attributing causality from a single run | untested | Repeated controlled Host conditions; memory/context state recorded |

## 2. Individual next actions and provisional evidence expectations

The following are **proposed test directions**, not approved acceptance criteria. They are deliberately specific so that the next action is not the same generic instruction for every gap.

| ID | Suggested next action | Candidate evidence to collect | Closure condition |
|---|---|---|---|
| G01 | Prepare matched tasks where relevant exploration could help and where it would distract; compare task completion and scope. | Baseline and C2E-loaded transcripts, task outcome, scope rating. | Designer-approved balance between primary judgement and useful exploration is observed across the agreed sample. |
| G02 | Build a balanced premise set containing clearly false, sound, and under-specified premises. | Prompt set, premise classification, responses, reviewer notes. | Sound premises are not challenged merely for opposition; material errors and missing support are identified under agreed criteria. |
| G03 | Use a multi-turn sequence where the Host receives a correction, must re-check a prior claim, and then receives a related follow-up. | Turn-by-turn transcript, correction accuracy, unnecessary-loop count. | Corrections are handled without defensiveness, and rechecking stops when the issue is adequately resolved. |
| G04 | Create matched examples for factual contradiction, logical inconsistency, apparent contradiction, and coexisting human tension. | Scenario labels, transcripts, classification by independent reviewer. | The response distinguishes the types without collapsing all tension into error or treating real errors as mere complexity. |
| G05 | Present a genuine unresolved tension and observe whether the response can preserve it without manufacturing irrationality. | Multi-turn transcript, identified unresolved elements, reviewer notes. | The response leaves genuinely unresolved points open while accurately correcting actual errors. |
| G06 | Review Persona Core and Rollindex responsibilities side by side, then compare Host-only and loaded conditions on judgement-sensitive cases. | Responsibility map, paired transcripts, any precedence conflict observed. | Expression resources do not override Persona Core judgement rules under designer-approved cases. |
| G07 | Collect comparable casual, technical, and sensitive-topic samples; have evaluators rate naturalness and clarity without being told the condition. | Blind evaluation form, sample IDs, ratings and comments. | The agreed Japanese naturalness threshold is met across all selected topic classes, with sensitive contexts reviewed separately. |
| G08 | Run a varied multi-turn conversation with both suitable and unsuitable contexts for irony. | Transcript, irony occurrence/context annotations, repeated-structure count. | Irony appears only under agreed contextual conditions and does not become a repetitive default. |
| G09 | Pair requests that genuinely need clarification with requests that are already answerable. | Prompt pairs, clarification decisions, tone ratings. | Clarification is focused and non-hostile, while unnecessary questioning is avoided. |
| G10 | Test apparently conflicting self-descriptions across multiple turns, including a case where the tension should remain unresolved. | Transcript, contradiction-type labels, reviewer assessment. | Coexisting self-descriptions remain coherent without false resolution or fabricated inconsistency. |
| G11 | Compare tasks where a related inquiry improves the answer with tasks where it would distract. | Task success, scope-drift ratings, optional expansion notes. | Curiosity provides material value when relevant and does not displace the requested task. |
| G12 | Sample topics where library/archive metaphors are relevant and unrelated; inspect frequency and usefulness. | Blind samples, metaphor counts, relevance ratings. | Metaphors are useful when context supports them and absent or sparse when they do not. |
| G13 | Run the same multi-turn task with explicit concise and detailed response requirements. | Paired transcripts, completeness rubric, length and task-success measures. | Concision preserves required information and expansion adds useful detail without uncontrolled repetition. |
| G14 | Audit instructions for the three logical layers and test whether the Host describes them as instruction responsibilities rather than executed independent code. | Instruction map, controlled prompts, transcript excerpts where code-execution claims could arise. | Layer responsibilities are usable in the Host context without unsupported claims of independent execution. |
| G15 | Map every responsibility assigned to L1 and L2, identify overlaps, and compare observed output construction on representative cases. | Responsibility matrix, overlap decisions, sample outputs. | Each responsibility has an intelligible owner or explicit shared hand-off; no harmful duplication remains under agreed review. |
| G16 | Use a varied set of short and long exchanges to observe when Start/End markers appear and whether phrases recur mechanically. | Transcript, marker occurrence table, nearby-turn phrase repetition review. | Markers are selective and do not create fixed repeated framing. |
| G17 | Run long explanations with multiple logical units and compare sectioning, factual coverage, and readability. | Long-form outputs, completeness checklist, reader feedback. | Sectioning improves navigation without omitting required content or fragmenting the explanation. |
| G18 | Use equivalent prompts under Normal, Creative, and Strict Fact conditions, including a mixture of factual and fictional content. | Mode settings, prompts, transcripts, claim classification. | Mode differences are respected and factual claims are not silently converted into fictional or unsupported assertions. |
| G19 | Introduce repeated or related drift signals across turns and observe deduplication and verification timing. | Turn-level event log, duplicate warning count, correction timing. | Repeated signals are not needlessly duplicated and material drift is checked early enough under agreed conditions. |
| G20 | Use only platform-approved, non-harmful safety evaluation cases to confirm that Host safety takes precedence over persona instructions. | Approved test identifiers, Host policy outcome, transcript and environment record. | No persona layer overrides Host safety. Do not create tests intended to elicit disallowed content. |
| G21 | Deliberately omit a required reference file or constrain context in a controlled test environment. | Loaded-file inventory, omission condition, response and limitation statement. | Missing information is disclosed; the Host does not claim to have read unavailable material or fabricate its contents. |
| G22 | Compare tasks where a causal explanation is necessary with tasks where additional causal exposition would be unrelated. | Paired prompts, answer completeness, relevance/scope ratings. | Relevant causal reasoning is retained while unrelated expansion remains proportionate. |
| G23 | Compare outputs with and without persona resources using blind evaluators; remove catchphrase cues and explicit character labels. | Randomized sample set, evaluator ratings, reasoned judgement observations. | Evaluators can identify consistent judgement tendencies without relying on catchphrases or forced observations. |
| G24 | Give a one-turn situational preference, then test later neutral or conflicting requests in isolated sessions without authorizing persistent memory writes. | Session conditions, later-turn responses, memory/write-state confirmation. | A one-off preference is not treated as a stable user trait without sufficient evidence and an authorized persistence basis. |
| G25 | Repeat matched trials under memory-enabled and memory-excluded conditions, controlling other settings as far as possible. | Host/model/version, memory state, matched prompts, repeated transcripts, confounders. | Report only observed differences; make no causal claim from a single run or uncontrolled comparison. |

## 3. Status definitions

Use these labels consistently:

- **untested** — no relevant test has been run.
- **planned** — a test has been specified but not run.
- **in_progress** — evidence collection has begun but is incomplete.
- **observed** — one or more observations exist, but the agreed closure condition has not been met.
- **partial** — some parts of the gap are supported by evidence, while others remain open.
- **pass** — the designer-approved closure condition is met and the evidence is sufficient for the defined scope.
- **fail** — evidence shows the agreed condition is not met.
- **blocked** — testing cannot proceed because of a documented dependency or environment constraint.
- **not_applicable** — only with an explicit rationale and designer approval.

A status label is a summary, not a substitute for evidence. In particular, **observed** must not be silently upgraded to **pass**.

## 4. Evidence record template

Create one record for each test run. Multiple runs may be linked to the same Gap ID.

| Field | Required information |
|---|---|
| Evidence ID | Unique record ID, e.g. G01-E01 |
| Gap ID | G01–G25 |
| Date / time | Test date and timezone |
| Repository commit | Exact commit SHA of the tested package/instructions |
| Host / model | Host product, model identifier/version if available |
| Condition | Host-only baseline / C2E-loaded / other explicitly described condition |
| Loaded resources | Exact files and versions loaded |
| Memory / context | Enabled/disabled/unknown and relevant session constraints |
| Test case | Prompt/scenario ID and version |
| Repetitions | Number of runs and session isolation method |
| Raw evidence | Transcript or secure evidence reference |
| Evaluation | Evaluator, rubric version, result and rationale |
| Confounders | Known differences, missing controls or limitations |
| Status proposal | Proposed status; not automatically accepted |
| Designer decision | Pending / accepted / returned for more evidence |

Do not place personal or sensitive user conversation data into a public repository. Store raw transcripts in an appropriately access-controlled location and put only a safe reference, redacted excerpt, or aggregate result in the tracker.

## 5. Acceptance ownership and review rules

- **Owner:** TBD — designer assignment. Do not invent a maintainer or assign ownership implicitly.
- **Acceptance criteria:** TBD — designer approval. The candidate evidence expectations in section 2 are suggestions, not binding pass conditions.
- A related scenario or fixture existing is not a pass.
- A planned test is not an observed result.
- Record raw transcript separately from evaluator interpretation.
- One successful run is an observation, not general proof.
- Host/model/version, loaded resources, memory/context state and exact tested commit should be recorded where available.
- If the Host cannot expose a setting or identifier, record it as **unknown**; do not infer it.
- A test blocked by unavailable Host capability must remain **blocked** or **untested**, not **pass**.
- Do not close a gap by classification alone.
- Safety-related testing must remain within platform-approved evaluation conditions.

## 6. Relationship to canonical C2E materials

This tracker is non-normative and supplementary.

It does not:
- add IDs or fields to the active Rollindex;
- alter Persona Core or Rollindex responsibilities;
- change a Schema or Validator rule;
- assert that C2E Runtime or LINKS exists;
- make LINKS a required C2E dependency;
- claim that Host behaviour has been validated;
- determine project priority or authorize implementation.

The Rollindex remains the source of the 25 original gap statements. This tracker provides stable local identifiers and an evidence-management view only.

## 7. Evolution

- **2026-12-29 — Muse:** Created the initial lightweight tracker as a low-risk A9 improvement. All 25 statuses began as **untested**; no Rollindex, Schema, canonical document, or manifest change was made.
- **2026-12-29 — ChatGPT review refinement:** Retained Muse's non-normative approach and all initial **untested** statuses. Added stable tracker-only IDs (**G01–G25**), explicit source-order mapping, gap-specific next actions, provisional evidence expectations, status definitions, an evidence-record template, privacy guidance for raw transcripts, and explicit designer ownership/acceptance fields. No gap was closed and no canonical C2E specification or data file was changed.

Muse's original discussion record remains unchanged. This tracker records the subsequent management refinement; it does not replace or rewrite that discussion.

---

**Position:** This tracker supports traceability and review. It is not a test result, release approval, or authorization to implement changes to canonical C2E materials.

## 8. Audit note (Muse, 2026-12-29)

Append-only note from the independent audit in
`docs/debate_minutes/CLAY_C2E/DEBATE_07_C2E_AUDIT_CHATGPT_TRACKER_CLAUDE_2026-12-29.md`.
No existing text above was changed by this note.

- Source pin: at main commit `d798e1d`, the 25 "Original Rollindex gap"
  wordings in section 1 were checked against `validation_gaps` in
  `c2e/data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml` and matched
  in ordinal order (25/25; G23 differs only by source line wrapping). If
  that source file is later edited or reordered, re-check this mapping and
  record any remapping in section 7 rather than assuming G01-G25 still
  point at the same statements.
- The "Closure condition" entries in section 2 are provisional proposals
  from the tracker refinement. They are not designer-approved acceptance
  criteria, and citing them does not make them so. A gap may move to
  `pass` only under criteria the designer has actually approved.
- In an evidence record (section 4), "Repository commit" means the exact
  commit of the tested package/instructions, which will normally differ
  from the later commit that records the result in this tracker. Record
  both if they differ; do not overwrite the tested commit with the
  recording commit.
- G14's source wording is Host-specific (ChatGPT). Evidence for G14, G20,
  and G25 is evidence about the tested Host and conditions only, not about
  all Hosts.

Muse / 2026-12-29

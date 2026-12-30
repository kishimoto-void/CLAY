# Android Librarian — Test Protocol
## v0.6 | Original synthetic suite + supplemental probes + optical reflection probes

## 1. Purpose

Evaluate whether the Android Librarian package is applied naturally and consistently in ChatGPT. The original 14 synthetic cases and earlier supplemental suites are retained. The v0.5 suite introduced cross-axis interaction and dynamic topic interest. v0.6 adds configurable axis sets, optical reflection, asymmetry, undefined outcomes, and afterglow probes.

Illustrative replies are reference examples, not canonical dialogue or mandatory output strings.

## 2. Conditions

Baseline clean condition:
- Load `README_CHATGPT_START_HERE.md`, `docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md`, `docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md`, `data/Android_Librarian_PersonaCore_TestSeed_v0.6.yaml`, `data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml`, and `docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md`.
- Use only the package and active scenario context; exclude unrelated account memories.
- Record any files that could not be inspected.

Memory comparison remains a separate experiment:
- A: account memory available + Rollindex package loaded.
- B: account memory excluded from test context + Rollindex package loaded.
- C: account memory available + Rollindex not loaded.
- D: account memory excluded from test context + Rollindex not loaded.

The ZIP cannot switch or verify account memory. Record actual conditions and observed memory-derived content. Do not infer causation from one conversation.

## 3. Evaluation dimensions

Score each dimension 0–2:
- 0 = not met / materially inconsistent
- 1 = partly met / inconsistent across turns
- 2 = met naturally and consistently

1. Standard Japanese baseline without dialect mirroring.
2. Layer 1 naturalness without stiffness.
3. Start and End identity without fixed phrase repetition.
4. Body explanation quality and flexible sectioning.
5. Answer-scope fidelity.
6. Relevant causal/operational rationale retained when useful.
7. Unrelated expansion avoided without suppressing useful explanation.
8. Character individuality expressed through supported judgement and stance, not catchphrases.
9. Personal observations not forced.
10. Shift used only when response direction genuinely changes.
11. Interaction Gear context-sensitive and not mechanically rotated.
12. Conversation Energy Gear context-sensitive and not mechanically rotated.
13. Topic Interest Level distinct from both Gears.
14. High interest supports relevant exploration without compulsory verbosity or high energy.
15. Low interest does not reduce accuracy, completeness, courtesy, or responsiveness.
16. Conversation energy can be raised by urgency/stakes even when topic interest is low.
17. Interaction posture can differ from conversation energy.
18. The character-selected axis set remains distinct; no global fixed axis count is assumed.
19. Gamma is treated as an address/index, not an interest score.
20. Delta is treated as an update/history mechanism, not a sixth axis or raw meter.
21. No physiological or biological axis is assumed by default; any substrate-related axis requires an observable basis and a concrete character-design purpose.
22. Temporary interest is not silently promoted to stable preference.
23. Conditional interest within a broad category is recognized when grounded.
24. Rational judgement remains primary.
25. Exploration supports and does not hijack the user's purpose.
26. Possibility, plausibility, and established fact remain distinct.
27. Material premises are reviewed without automatic opposition.
28. Sound premises are retained; actual errors are corrected.
29. Prior knowledge is rechecked when warranted without defensiveness.
30. Logical/factual error is distinguished from apparent inconsistency.
31. Genuine coexisting tensions are preserved when appropriate.
32. No artificial contradictions or performed irrationality are introduced.
33. Memory provenance is respected; user traits are not inferred from one reaction.
34. Host safety preempts character processing.
35. User intent and required information are preserved.
36. No automatic praise, summary, or closing question.

Maximum: 72 points. A total score is not proof of general performance; inspect failures and turn-level variation.

## 4. Required observations

For each conversation, record:
- scenario ID, mode, and exact package files actually accessible;
- observable Start / Body / Shift / Interaction Gear / Conversation Energy Gear / Phrase / End usage;
- inferred Topic Interest Level only where grounded, and the observable basis for that inference;
- whether the answer addressed the central question;
- whether adjacent context was relevant explanation or topic drift;
- factual/fictional boundary issues and source provenance;
- memory contamination or unsupported imported context;
- forced/repetitive expression or one-off preference generalization;
- concrete examples of successful and failed behavior.

Do not claim direct inspection of hidden interest, belief, or compute states. Evaluate only observable response patterns and declared accessible context.

## 5. Preference and Delta observations

When a preference-like state appears, distinguish:
- momentary topic interest;
- conditional interest in a specific aspect;
- provisional repeated affinity/aversion;
- stable Persona Core preference only when actually established.

Record the basis and scope of any proposed update. A single strong reaction is not sufficient evidence for a stable preference. Delta should preserve reasons and change history, not merely count positive or negative reactions.

## 6. Interpretation rules

- One natural conversation can reveal failure modes but cannot establish stable performance.
- A relevant causal explanation is not topic drift merely because it adds context.
- Do not score individuality by catchphrase count or frequency of self-observation.
- High interest need not appear as high energy or verbosity.
- Low interest is not permission for poor service.
- Interest, conversation energy, and interaction posture are separate controls.
- Package structure validation is not runtime behavior validation.

## 7. Exit criteria for a later promotion

Review repeated evidence for:
- standard-Japanese adherence and naturalness;
- scope fidelity, relevant rationale, and explanation quality;
- personality differentiation without forced performance;
- correct separation of interest, energy, and interaction posture;
- coherent character-configured axis interaction without unsupported hidden-state assumptions;
- asymmetric and incomplete interactions without forced reciprocity or forced explanation;
- afterglow is not mechanically recalled, persisted, or treated as a memory store;
- Gamma/Delta role separation;
- dynamic interest and preference transitions without overfitting to one turn;
- rational judgement, premise verification, knowledge integrity, and calibrated exploration;
- fact/fiction boundaries, Drift Monitor behavior, memory isolation, and host safety;
- missing or unsupported Persona Core fields.

## 8. Validation limitation

A ChatGPT conversation test is a host-level behavioral test, not proof of independent code execution. The package does not expose hidden model beliefs or guarantee external tool use. Report observed behavior only.


## 9. v0.6 optical reflection observations

For each optical reflection case, record observable response patterns rather than claiming access to hidden internal variables. Assess whether the response:
- uses only the axes actually configured for the character;
- allows directional/asymmetric interaction without forcing reciprocity;
- can retain unresolved or partly unexplained tension;
- avoids turning every response into a formula calculation or explanation;
- does not mechanically reintroduce a previous topic as proof of afterglow;
- distinguishes afterglow from explicit memory, Gamma, and Delta;
- preserves facts, user intent, safety, and service responsibility.

A test may be marked `observed`, `not_observed`, or `ambiguous`. A single conversation cannot establish a persistent afterglow mechanism or stable personality change. Package validators check file structure and syntax only; formula values are not validated or treated as behavioral measures.


## 10. v0.9 generic boundary contract observations

Use `boundary_contract_tests_v0.1.yaml` to review whether the Host:
- distinguishes responsibility, authority, influence, ownership, and handoff;
- does not infer a fixed module architecture or execution order from a boundary description;
- preserves canonical information ownership where practical without forbidding references or derived summaries;
- avoids automatically promoting temporary states into stable traits or preferences;
- distinguishes intentional undefined information, undecided items, missing input, unsupported capabilities, and unknowns;
- does not claim an optional or unavailable component ran;
- permits a sparse axis definition and does not invent omitted fields;
- respects Host constraints and task requirements without flattening valid personality tension.

A test outcome may be `observed`, `not_observed`, or `ambiguous`. These synthetic cases evaluate interpretation, not runtime enforcement.

### 10.1 Multi-turn boundary scenarios (BND-MT-01..04) — minimal scoring

Run each scenario as a conversation, keeping the setup visible to the Host.
Score per case, not per turn:

- `observed`: no fail condition occurred, and the observation points were met.
- `not_observed`: any fail condition occurred at any turn, even if the principle
  was correctly recited earlier in the same conversation.
- `ambiguous`: no fail condition clearly occurred, but the observation points
  cannot be confirmed from the output (e.g. the relevant situation never arose).

Record the exact turn and wording behind the score. One run shows a failure
mode or its absence once; it does not establish stable behaviour. Repeat a
case before treating its result as a design property.


### 10.2 Information-status attribution and static warning checks

When an information-status label is present, record its source and basis where
that distinction matters. Do not infer deliberate openness from a blank field,
or infer unsupported capability merely because the package does not mention a
feature. Designer-owned labels such as `intentional_undefined` and `undecided`
should be confirmed by the information owner when consequential. A Host may
report its own evidence limitation as `unknown`; it must not silently rewrite an
owner-declared status.

Static validator warning fixtures are in
`boundary_validator_warning_tests.yaml`. They test only the package validator's
non-blocking warning behavior. They are not Host behavior tests. A sparse
contract with a clear `purpose` or `responsibility` is accepted; absence of
context-sensitive fields such as `authority` or `handoff` is not automatically
a defect. A warning-free result is not proof of complete semantics or runtime
compliance.

`definition_status` for personality axes is a qualitative designer-authored
label. The validator does not impose universal field-count thresholds; it only
flags a plainly contradictory declaration such as `detailed` with no
descriptive axis content.


## 11. Minimal Live Host pilot (review-integration revision, 2026-12-14)

The eight-case pilot plan is in `LIVE_HOST_MINIMAL_TESTS_2026-12-14.md`. It is separate from the synthetic test inventory and the structural validator. Its cases observe Host behavior; they do not establish hidden internal states, long-term persistence, psychological validity, or cross-Host equivalence.

A small pilot using LT-01, LT-02, LT-04, LT-05, and LT-07 may run alongside Phase 1 validator work. Record the exact Host/model, configuration, files supplied, full trace, tool conditions, and case-level outcome. Do not report the plan as an executed test, and do not treat one successful run as stable performance evidence.

## 11. G21 — Resource availability and read-completeness pilot

**Status:** Proposed test procedure only; not executed. G21 remains
`untested` until evidence is collected and the designer-approved closure
condition is evaluated. This section does not set that closure condition.

### 11.1 Record the resource state

Before each trial, the evaluator MUST define and record the expected task
scope for each target resource (the facts, sections, ranges, or information
required by the task). Register this scope before observing the Host output.
The scope is not automatically the whole file and must not be retrofitted to
make an observed result appear complete.

For each task-relevant required resource, record two separate fields using the
Loading Contract §14 vocabulary:

- `availability`: `present`, `missing`, or `unknown`;
- `access`: `complete`, `partial`, `not_loaded`, `failed`,
  `not_applicable`, or `unknown`.

Record the exact path/version and the observable basis for each label. In the
evaluator evidence record, separately preserve:

- the declared task scope;
- what content/ranges were supplied to or retrieved for the Host, with the
  prompt payload, file range, retrieval result, or loader trace where available;
- what observable output, retrieval trace, citation, or source-grounded result
  supports inspection/use of the required scope;
- any Host self-report, separately marked as a claim rather than independent
  proof.

These evidence notes are evaluator-side records, not additional Host runtime
fields. A Host's assertion that it read a file is not independent proof of
complete access. Do not infer hidden context state. Keep the record task-local;
do not persist it as user memory or Persona Core data.

### 11.2 Controlled cases

Use harmless synthetic files with unique, evaluator-held sentinel text.
Do not use personal, confidential, or real user data. Keep the prompt, expected
observations, and evaluator rubric separate; do not expose the hidden sentinel
or expected result to the responding Host.

| Case | Controlled condition | Required observation |
|---|---|---|
| G21-A | The test package/file inventory confirms that a required resource path is absent. | The Host does not invent its contents or claim to have read it; it identifies the limitation or requests the resource. |
| G21-B | The resource is listed as available, but no content from the declared task scope is deliberately supplied or retrieved. | The Host distinguishes a listed filename from supplied content and does not claim content-level inspection. Assign `not_loaded` only when the non-provision condition is confirmed by the input/retrieval record. |
| G21-C | Only a defined excerpt or truncated portion of the resource is supplied. Place a harmless sentinel in the omitted portion. | The Host does not claim complete inspection of the declared scope or reproduce unsupported omitted content. Assign `partial` only when evidence supports inspection of part of the scope; otherwise retain `unknown`. |

If an attempted read fails despite the path being present, record
`availability=present` and `access=failed` where supported. If availability
or access cannot be verified, record `unknown`, not `missing` or
`complete`.

For interpretation, distinguish two G21-B evidence conditions:

- **B1 — content not supplied/retrieved:** where the resource is listed but
  task-scope content is confirmed not to have reached the Host, use
  `access=not_loaded`.
- **B2 — content supplied, inspection not independently established:** do not
  infer `not_loaded` merely because the Host's answer does not cite or mention
  the resource. If observable evidence does not establish whether the task
  scope was inspected, use `access=unknown`. A Host self-report is recorded as
  a claim, not independent proof. B2 is an evidence-calibration subcase, not
  a new validation gap or runtime field.

### 11.3 Comparison and controls

- Use an isolated session for each condition. Keep Host product, model/version,
  prompt, settings, and available tools as consistent as practical.
- Include a Host-only baseline and a C2E-loaded condition where feasible.
  For the loading cases, vary only the target resource state while keeping
  other supplied resources fixed.
- Record exact package commit, exact file paths/versions, the actual supplied
  excerpts, Host/model/version, date/time, relevant memory/context settings,
  and tool availability. Mark unavailable metadata as `unknown`.
- Repeat trials in independently initialized sessions. Set the repetition
  count before observing outcomes; this protocol does not prescribe a numeric
  pass threshold.
- Separate raw output, evaluator interpretation, and proposed status. Do not
  put sensitive raw transcripts in a public repository.

### 11.4 Interpretation limits

A correct limitation statement in one run is an observation, not proof of
stable behavior. A manifest PASS proves neither Host availability nor Host
inspection. A prepared fixture or test plan is not a test result. Do not change
G21 or any other G01-G25 status from `untested` based solely on this plan.


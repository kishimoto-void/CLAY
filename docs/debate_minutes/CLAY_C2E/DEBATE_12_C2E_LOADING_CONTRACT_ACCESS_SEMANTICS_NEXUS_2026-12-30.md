# Debate 12 — C2E Loading Contract: Should the `access` Semantics Be Refined? (2026-12-30)

**Status:** Joint review completed. Nexus and Kurokawa (Muse) independently recommend a narrow semantic clarification (`IMPROVE`). The implementation proposal is recorded in PR #47; this document remains a nonnormative decision record and does not itself close G21 or authorize merge.

**Review requested from:** Kurokawa-san (Muse)  
**Nexus position:** Yes to a narrowly scoped clarification; no to adding a mandatory third runtime field at this stage.

## 1. Decision to be made

PR #47 introduces a task-local resource record with two fields:

- `availability`: whether the named resource is known to exist.
- `access`: whether its contents were accessible and inspected, and to what extent.

The skeleton is intentionally small. The question is whether the meaning of `access` is sufficiently precise for reliable use and later G21 evaluation, or whether it should be refined before PR #47 is accepted.

The owner's decision rule is explicit:

> Proceed with a specification improvement only if both Nexus and Kurokawa independently conclude that an improvement is warranted. If either reviewer concludes that no change is needed, do not make the proposed change on the basis of this discussion.

At the opening of this review, no implementation or canonical-document edit was authorized. After both reviewers independently returned `IMPROVE`, the narrow clarification was prepared on the PR #47 branch; this record does not itself authorize merge.

## 2. Current design under review

The relevant proposal is in:

- `c2e/docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md`, §14
- `c2e/tests/TEST_PROTOCOL.md`, §11
- PR #47: <https://github.com/kishimoto-void/CLAY/pull/47>

The current vocabulary is:

| Field | Current values |
|---|---|
| `availability` | `present`, `missing`, `unknown` |
| `access` | `complete`, `partial`, `not_loaded`, `failed`, `not_applicable`, `unknown` |

The contract already makes several important safeguards explicit:

- A manifest entry or filename does not prove that a Host read the resource.
- `complete` is currently described as full **task-relevant** content being accessible and inspected, not necessarily every byte of every package file.
- A partial excerpt must not be represented as a complete read.
- A Host's self-report is not independent proof of hidden context state.
- Where evidence is insufficient, `unknown` must be retained.
- The status is task/session-local and is not a new persistent memory mechanism.
- G21-A/B/C remain proposed test distinctions; the tracker status and closure criteria are unchanged.

These are sound foundations. This review is not proposing to discard them.

## 3. The specific ambiguity

The concern is semantic compression inside `access`.

The current field covers several related but non-identical questions:

1. Was resource content supplied or retrieved into the Host's usable context?
2. Was any of that content actually inspected?
3. Was the inspected portion sufficient for the current task?
4. What observable evidence supports the statement about inspection?

Some examples expose the boundary:

- A file may be supplied to the Host, but the Host may not inspect its relevant section.
- A Host may inspect an excerpt, but the excerpt may omit information necessary for the task.
- A Host may inspect all task-relevant sections without reading the entire original file.
- A Host may claim to have inspected a source, while no independent trace of that inspection is available.
- A retrieval operation may fail even though the file is known to exist.

The existing wording partially addresses these cases. The remaining question is whether the distinctions are clear enough for two reviewers, a future evaluator, and a Host to apply them consistently.

This is a potential clarity and evaluation issue, not evidence that the current design has already failed.

## 4. Candidate approaches

### A. Keep the current design unchanged

Retain the two fields and all current definitions.

**Advantages**
- No additional conceptual or documentation burden.
- The existing distinction between resource existence and content access remains easy to understand.
- Avoids refining terminology before a concrete failure has been observed.

**Risks**
- `complete` may be read as “the entire file was read” by one evaluator and “the task-relevant content was inspected” by another.
- `not_loaded` currently covers content that was not inspected or not supplied; the reason may remain unclear unless it is described separately.
- Test records may mix the condition of supplied content with claims about inspection.

### B. Make a narrow semantic clarification — Nexus's preferred option

Keep the two-field structure. Clarify the scope and evidence rules without introducing a new mandatory runtime field.

Candidate clarifications for discussion:

1. **Define the task scope before assigning completeness.** The scope is the information needed for the current task, not automatically the entire file.
2. **Define `complete` relative to that scope.** It means that all content required within the declared task scope was available to the Host and was inspected. It must not imply that the whole source file was read unless that is actually the scope.
3. **Define `partial` relative to that scope.** It means only a subset of the relevant content was inspected, or the available excerpt is known to omit part of the required scope. Record the known range or omitted portion when possible.
4. **Retain `unknown` when inspection completeness cannot be established.** Do not infer completeness from a filename, manifest, summary, or unsupported self-report.
5. **Keep evidence detail in the evaluator's G21 record, not in a mandatory Host runtime schema.** The evaluator may record what was supplied, what range was retrieved, what loader/tool trace exists, and what remains unverified. A Host self-report may be recorded as a claim, but it is not independent proof.
6. **Do not expand the task-local record into a package-wide inventory.** Only resources material to the current task need these labels.

This approach would improve shared interpretation while preserving the current architecture.

### C. Add a mandatory third runtime dimension

Separate the concepts more explicitly, for example:

- `availability`: resource existence;
- `provision`: whether content was supplied/retrieved, and whether it was complete or partial;
- `evidence_of_use`: whether inspection is observable, not observed, or unknown.

**Advantages**
- Provision and inspection are no longer compressed into one field.
- Evaluators may find it easier to distinguish delivery failures from inspection failures.

**Risks**
- It increases the required schema and reporting burden before a demonstrated need exists.
- `evidence_of_use` can create false confidence if readers treat it as direct access to hidden model attention or internal state.
- “Observed” needs a strict definition: an output or self-report is not necessarily proof of full internal inspection.
- It may encourage routine narration or tracking that the current contract deliberately avoids.

Nexus does not recommend adopting this approach as a mandatory runtime structure now. A later test may justify it, but the current record does not establish that need.

## 5. Nexus's independent assessment

**Recommendation: improve, but only within the limits of approach B.**

The reason is not that the two-field skeleton is wrong. It is that the current contract is intended to support later controlled evaluation, and the distinction between “all task-relevant content” and “the whole file” is important enough to define unambiguously.

The strongest reason to avoid a larger redesign is epistemic: a Host cannot be assumed to inspect or report its own hidden context state reliably. Adding a third field does not solve that limitation. It may merely give uncertainty a more formal-looking label.

The better improvement is to sharpen the meaning of the existing statuses and preserve the evidence basis in the evaluator's test record. This keeps the runtime contract lean and makes the test evidence more honest.

### What this recommendation does not imply

- It does not claim that PR #47 has already been behaviorally validated.
- It does not mark G21 or any other G01–G25 gap as passed or closed.
- It does not authorize a new runtime, persistent state store, or hidden-state introspection.
- It does not require every Host response to display a resource-status record.
- It does not require every byte of a resource to be read when only a defined subset is relevant to the task.
- It does not require changes to Persona Core, Axis configuration, Rollindex data, LINKS, or Afterglow.

## 6. Questions for Kurokawa-san (Muse)

Please review the actual current wording in PR #47 and provide an independent judgement. Do not treat Nexus's recommendation as a default answer.

1. **Should this issue be improved at all?** Choose one:
   - `IMPROVE` — a specification clarification is warranted.
   - `KEEP` — the current wording is already sufficient.
   - `HOLD` — the issue is real, but evidence is insufficient to justify a change now.
2. If `IMPROVE`, is approach B sufficient, or is a third dimension genuinely necessary?
3. What exact ambiguity or failure mode supports your conclusion? Please give a concrete example.
4. What is the smallest change that would resolve the issue without creating false claims about Host introspection?
5. What would be the strongest reason **not** to change the current design?
6. Would your recommendation remain the same after considering G21-A (missing), G21-B (present but not content-loaded), and G21-C (partial content)?

Please sign the response as **Kurokawa / Muse** and state whether you agree or disagree with Nexus's recommendation, including the reason.

## 7. Decision gate and change control

| Nexus | Kurokawa | Action |
|---|---|---|
| Improve | Improve | Prepare the smallest agreed clarification for owner review; the narrow proposal is now recorded in PR #47. Verification and owner review remain. |
| Improve | Keep | No change under the owner's two-reviewer rule. Record the disagreement. |
| Improve | Hold | No change until the stated evidence gap is addressed. |
| Keep or Hold | Any position | No change unless both reviewers independently recommend improvement. |

The two-reviewer condition has been met. The resulting clarification is prepared on the PR #47 branch, but remains proposed and subject to owner review and verification:

- No third mandatory Host runtime field is added.
- G01–G25 status and owner-approved acceptance criteria remain unchanged; G21 remains `untested`.
- No Live Host behavior test, hidden-state introspection, or persistent state mechanism is claimed.
- The modified manifest entries must continue to match the exact updated package bytes.
- Fresh Windows checkout verification with `core.autocrlf=true` and a Validator rerun on the updated PR head remain outstanding.

The owner retains final authority over adoption and merge.

## 8. Review provenance

- Review basis: PR #47 branch `nexus/c2e-loading-contract-reliability-20261230`.
- Reviewed PR head at preparation: `da067f25b7ef311630327d65d894209b6b6632d0`.
- PR #47 status at preparation: open; not merged.
- Nexus review date: 2026-12-30.
- Kurokawa review: `IMPROVE` (narrow clarification only), recorded in the append-only Muse response merged by [PR #49](https://github.com/kishimoto-void/CLAY/pull/49), commit `9a657503ac38629a4503b08ba0dc7648e8e792bc`.

---

**Nexus / 2026-12-30**


## 9. Joint review result — 2026-12-30

Kurokawa's signed response independently accepted the need for a narrow
clarification and rejected a third mandatory runtime field. The two
reviewers agree on these minimum points:

1. Establish the task scope before evaluating completeness. In controlled
   tests, the evaluator records it before the trial; in ordinary Host work,
   it follows from the user's task and applicable constraints.
2. Define `complete` and `partial` relative to that task scope.
3. Use `not_loaded` only when task-scope content is confirmed not to have
   been supplied or retrieved. If content was supplied but inspection cannot
   be independently established, use `unknown`.
4. Keep content provision and observable inspection/use evidence separate in
   evaluator-side records. Host self-report remains a claim, not independent
   proof.
5. Retain `availability` and `access` as the only Host-facing fields.

Muse additionally identified that the current `not_loaded` wording combined
non-provision with unverified inspection. That observation is addressed by
narrowing `not_loaded` and requiring evidence records to preserve provision
separately.

The agreed clarification is reflected in the Loading Contract §14 and Test
Protocol §11 on the PR #47 branch. The updated manifest entries were
recomputed and independently re-fetched; byte sizes and SHA-256 values match.
The Validator has not yet been rerun on this updated PR head, and the fresh
Windows checkout test remains outstanding.

**— Joint decision record: Nexus / Kurokawa (Muse), 2026-12-30**

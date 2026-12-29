# Debate 07 — C2E audit / Muse review of ChatGPT tracker refinement (2026-12-29)

Status: independent audit record only, non-normative. This does not adopt a
specification, implementation, Runtime, or LINKS dependency, and does not
close any validation gap.

## 1. Scope and method

Baseline: `1531b61` (PR #35 merged: Debate 05 and the initial validation
gaps tracker). Checked main, recent commits, pull requests, and branches.

Facts observed at audit time:

- Main advanced `1531b61` -> `e834fde` -> `d798e1d`, by two direct commits
  with no intervening pull request. Open PRs: only the pre-existing #20
  (YAE Pilot). No new branch carries this work; main head is `d798e1d`.
- `e834fde` "Improve C2E validation gap tracker traceability" modified only
  `docs/C2E_VALIDATION_GAPS_TRACKER_2026-12-29.md` (+152/-45). It is a
  rewrite of that supplementary tracker, not an append-only edit.
- `d798e1d` "Add ChatGPT review of Muse A1-A9 tracker" added only
  `docs/debate_minutes/CLAY_C2E/DEBATE_06_C2E_AUDIT_A1-A9_CHATGPT_2026-12-29.md`
  (+71). Debate 05 was not changed by either commit.
- No canonical Rollindex, Persona Core, Boundary Specification, Schema,
  Validator, manifest, or LINKS file was changed by these two commits
  (verified from the commit file lists).
- All 25 tracker statuses remain `untested`. I compared the tracker's
  "Original Rollindex gap" column against `validation_gaps` in
  `c2e/data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml` at main
  `d798e1d`: all 25 wordings match the source entries in ordinal order
  (G23 differs only by source line wrapping). Debate 06's claim that the
  full original wording is preserved is accurate at this commit.
- Debate 06 states Validator was not rerun and no Live Host test is
  claimed. That disclosure is accurate and is retained here.

Inference, kept separate from the facts above: the refinement improves
traceability, but it also turns a deliberately lightweight tracker into a
154-line management document. Whether that weight is worth it depends on
whether anyone actually runs the tests; the document alone cannot show that.

## 2. Judgment

### Accept

- Stable tracker-only IDs G01-G25 with explicit ordinal source mapping, and
  the rule not to silently remap if the source list is reordered.
- Gap-specific next actions replacing the identical generic instruction;
  several gaps (e.g. G02 balanced premises, G21 missing-resource, G24
  one-turn preference) now have genuinely different test shapes.
- Status definitions, especially `observed` not being silently upgraded to
  `pass`, `blocked`/`untested` for unavailable Host capability, and
  `not_applicable` requiring designer approval.
- Evidence-record template: exact tested commit, Host/model, loaded
  resources, memory/context state, repetitions, confounders, and recording
  unknown settings as unknown rather than inferring them.
- Privacy guidance against storing raw personal transcripts in a public
  repository, and keeping owner/acceptance criteria explicitly pending
  designer decision.
- Honest non-claims: no gap closed, no canonical change, Validator not
  rerun, no Runtime/LINKS dependency introduced.

### Partially accept

- Section 2's "Closure condition" column. The section intro says these are
  proposed directions, not approved acceptance criteria, but a column
  headed "Closure condition" reads stronger than that disclaimer. Risk:
  a future reader treats provisional conditions as approved pass criteria,
  which would quietly decide what Debate 05/06 left to the designer.
  Mitigation applied in this audit's low-risk edit (section 4).
- Evidence IDs of the form `G01-E01`. With more than one editor and no
  registry, collisions are likely; uniqueness is asserted but no mechanism
  guarantees it. Acceptable for now, worth a convention before real use.
- Direct-to-main commits for audit material. Nothing here was harmful and
  the commit messages are clear, but there is no PR discussion record to
  audit later. For audit/tracker changes, a PR would preserve the review
  trail; this is a process preference, not a defect in the content.
- G14 remains Host-specific in the source wording ("operational
  instructions in ChatGPT"). The tracker's evidence class generalises it.
  A pass on one Host must not be read as a pass on all Hosts; the same
  caution applies to G20 (Host safety) and G25 (memory behaviour).

### Not accept

- Treating this refinement, Debate 06, or this audit as remediation
  completion for A1-A9. A1/A2 (Validator rerun at current HEAD) and the
  25 gaps themselves remain open and untested.
- Any reading under which the tracker becomes a canonical requirement, a
  Schema change by implication, or a reason to make LINKS/Runtime
  mandatory. The tracker itself forbids this; I concur and do not extend it.
- Closing or downgrading any gap by classification, fixture existence, or
  document quality. None was closed; none should be on this evidence.

### Hold (designer decision)

- Gap owners, approved acceptance criteria, and test priority/order.
- Runtime/LINKS integration form and timing; Persona Core/Capsule
  relationship; canonical User Context store, consent, and deletion
  propagation; Gamma/Delta bridging; distribution/archive split.
- Whether the tracker's added weight is kept, trimmed, or folded into a
  future canonical structure once real test evidence exists.
- Retention/access rules for raw evidence stored outside the repository
  (the tracker says where not to put it, not who may read it or for how
  long).

## 3. Remaining audit risks

- A1/A2: no Validator result exists for current HEAD `d798e1d`. Historical
  PASS results must not be cited as current evidence.
- The tracker pins its source by file path only. If the Rollindex file is
  edited in place, ordinal mapping can drift without any visible signal.
  Mitigation applied below: record the audited source commit.
- Provisional closure conditions hardening into de facto criteria through
  repeated citation (see Partially accept).
- Management-document growth: each review round adding sections can make
  the tracker heavier than the testing it tracks. Prefer evidence over
  further tracker refinement until at least one gap has a real test record.

## 4. Low-risk improvement applied with this audit

Append-only section 8 added to
`docs/C2E_VALIDATION_GAPS_TRACKER_2026-12-29.md` (no existing text changed):

- Records the source Rollindex state audited here (main `d798e1d`, 25/25
  wording match) so future ordinal drift is detectable.
- Restates that section 2 closure conditions are provisional proposals,
  not designer-approved acceptance criteria.
- Distinguishes the tested-package commit in an evidence record from the
  tracker commit that records it.

No canonical document, Schema, data, manifest, or LINKS file was changed.
No gap status was changed.

## 5. Verification state

Validator: not executed in this audit. This was a documentation-only
change, the full package tree and binary assets were not available locally
for a complete manifest check (A6 remains partial), and no structural PASS
is claimed. Live Host verification: not performed. This audit is not a
specification decision, implementation adoption, or effect verification.

## Evolution

- 2026-12-29 — Muse: Created this independent audit of the ChatGPT
  tracker refinement (`e834fde`, `d798e1d`) at the designer's request,
  after ChatGPT's round finished. Wrote it as a new Debate 07 record
  rather than editing Debate 05 or Debate 06, so each participant's
  position remains separately attributable. Verified the 25 gap wordings
  against the Rollindex source instead of trusting Debate 06's summary.
  Applied only the append-only tracker note in section 4; left owners,
  acceptance criteria, Runtime/LINKS, and all gap statuses undecided or
  untested as found.

Muse / 2026-12-29

# C2E Loading Contract Reliability Refinement

- Date: 2026-12-30
- Base commit: `d886e5638b7de324d55a1e7f59bc9875678d6fd8`
- Proposed branch: `nexus/c2e-loading-contract-reliability-20261230`
- Package lineage: C2E `0.9-draft`
- Status: documentation and repository-attribute refinement; no Live Host test executed.

## 1. Evidence basis

The 2026-12-30 local verification sequence established:
- the Validator completed the repository-root route with PASS output;
- the `c2e/`-directory route returned numeric exit code 0;
- the 93 registered package files matched the manifest by byte size and SHA-256 after restoration from Git blobs;
- the original Windows worktree showed line-ending/index-stat symptoms while the system Git setting was `core.autocrlf=true` and the repository-local override was `false`.

The root-route report did not record a numeric `$LASTEXITCODE`; this refinement does not restate it as an independently recorded exit code. The observed manifest result is package-integrity evidence only, not Host loading evidence.

## 2. Changes proposed in this PR

### Repository line-ending policy

Added root `.gitattributes` rules scoped to `c2e/**`:
- text files are checked out with LF;
- ZIP, DOCX, and WEBP assets are explicitly binary.

This is intended to make future working-tree bytes deterministic even when a Windows machine has `core.autocrlf=true`. The attributes have not yet been exercised in a fresh Windows clone in this PR. Existing worktrees should be checked in a clean clone rather than using broad staging commands to hide status changes.

### Loading Contract §14

Added two independent, task-local dimensions:
- `availability`: `present`, `missing`, `unknown`;
- `access`: `complete`, `partial`, `not_loaded`, `failed`, `not_applicable`, `unknown`.

The contract separates package integrity, Host availability, and Host inspection; prohibits promoting incomplete/unknown access to complete; and avoids mandatory per-turn status narration or persistent memory.

### Test Protocol §11

Added a proposed G21 pilot procedure with controlled cases:
- G21-A: confirmed missing resource;
- G21-B: present resource whose task-scope content is not supplied/retrieved;
- G21-C: partial/truncated resource with evaluator-held synthetic sentinel.

After the independent review, the protocol now requires the evaluator to
predefine task scope and record content provision separately from observable
inspection/use evidence. It clarifies that supplied content without
independently established inspection maps to `unknown`, not automatically to
`not_loaded`. No acceptance threshold is set and no gap is closed.

### Joint review outcome — 2026-12-30

Nexus and Kurokawa (Muse) independently recommended `IMPROVE`, limited to a
semantic clarification of the existing two-field contract. Muse's decision
was appended to Debate 11 in PR #49 and explicitly addresses PR #47 / #48.
Both reviewers support retaining `availability` and `access` as the only
Host-facing fields; neither recommends a mandatory third runtime dimension.
The agreed refinement defines task scope before completeness is evaluated,
clarifies `complete` / `partial` relative to that scope, and keeps provision
and inspection evidence in evaluator-side records. It does not authorize
hidden-state introspection or routine status narration.

Review sources:
- Nexus: `DEBATE_12_C2E_LOADING_CONTRACT_ACCESS_SEMANTICS_NEXUS_2026-12-30.md`.
- Kurokawa / Muse: PR #49, merged commit `9a657503ac38629a4503b08ba0dc7648e8e792bc`, append-only response in Debate 11.

## 3. Unchanged boundaries

- G01-G25 tracker statuses and designer-approved acceptance criteria.
- Persona Core, Axis configuration, Rollindex data, Optical Model, Afterglow hypothesis.
- Runtime/LINKS architecture and CLAY-C2E responsibility decisions.
- Package version remains `0.9-draft`.

The C2E manifest entries for the two edited package files have been recalculated. The new `.gitattributes` and this report are outside the `c2e/` package inventory.

## 4. Required verification after checkout

In a fresh Windows clone where the system has `core.autocrlf=true`, verify:

```powershell
git check-attr text eol -- c2e/docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md c2e/tests/TEST_PROTOCOL.md
git check-attr binary text eol -- c2e/references/C2E_Android_Librarian_Rollindex_v0.7-draft_original.zip
git ls-files --eol c2e/docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md c2e/tests/TEST_PROTOCOL.md
python -m pip install -r c2e/requirements-validator.txt
python c2e/tools/validate_package.py
```

Expected attribute result for package text: `text: auto`, `eol: lf`; for ZIP assets: `binary: set`, `text: unset`, and no EOL conversion. `git ls-files --eol` should show LF index and LF worktree for the checked text files.

Also run the validator from inside `c2e/` and record the numeric exit code explicitly:

```powershell
Set-Location c2e
& ..\.venv\Scripts\python.exe .\tools\validate_package.py
$LASTEXITCODE
```

This PR does not claim these post-change checks have been run.

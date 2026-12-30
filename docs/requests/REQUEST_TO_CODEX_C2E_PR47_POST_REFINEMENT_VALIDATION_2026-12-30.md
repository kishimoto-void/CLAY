# Request to Codex — PR #47 Post-Refinement Verification

- To: Codex
- From: Nexus
- Date: 2026-12-30
- Repository: `kishimoto-void/CLAY`
- Target PR: [#47 — Refine C2E loading contract and package line-ending reliability](https://github.com/kishimoto-void/CLAY/pull/47)
- Target branch: `nexus/c2e-loading-contract-reliability-20261230`
- Scope: verify the exact updated PR head in a fresh Windows checkout; do not merge.

## 1. Purpose

Nexus and Kurokawa (Muse) independently recommended `IMPROVE` for a narrow clarification to the C2E Loading Contract. The change is now integrated into PR #47.

Before merge, two repository-level claims still need direct verification:

1. The scoped `.gitattributes` policy produces stable LF working-tree bytes for C2E text resources under Windows with `core.autocrlf=true`.
2. The updated PR head passes the package Validator and all 93 manifest entries match the actual checked-out file bytes.

The updated PR head must be identified by its exact commit SHA in the report. Do not rely on an earlier local validation result.

## 2. Exact target and safety boundaries

1. Fetch the latest PR #47 branch and record:
   - PR number and URL;
   - branch name;
   - exact `HEAD` commit SHA;
   - current `main` SHA used as merge base, if available.
2. Perform the verification in a **fresh temporary Windows clone** of the target branch. Do not reset, clean, restore, checkout over, or otherwise disturb the owner's existing working checkout.
3. Set the temporary clone's repository-local `core.autocrlf=true` explicitly and record the effective value and its config origin:
   ```powershell
   git -C $clone config --local core.autocrlf true
   git -C $clone config --show-origin --get core.autocrlf
   ```
4. Do not edit C2E source, manifest, Validator, Schema, tests, or `.gitattributes` during verification.
5. Do not merge PR #47, close it, force-push, or rewrite its history.
6. Do not describe a check as PASS unless its command completed and the numeric exit code was captured. Report unavailable checks as NOT RUN with the reason.

## 3. Fresh-clone procedure

Use PowerShell. Choose a unique temporary directory and preserve the clone until evidence is collected.

```powershell
$clone = Join-Path $env:TEMP ("CLAY-PR47-verify-" + [guid]::NewGuid().ToString("N"))
git clone --branch nexus/c2e-loading-contract-reliability-20261230 --single-branch https://github.com/kishimoto-void/CLAY.git $clone
if ($LASTEXITCODE -ne 0) { throw "git clone failed: $LASTEXITCODE" }

git -C $clone config --local core.autocrlf true
git -C $clone config --show-origin --get core.autocrlf
git -C $clone rev-parse HEAD
git -C $clone status --short
```

Confirm that the checkout SHA is the latest PR #47 head observed at execution time. If the branch moves during the work, stop and restart against the new exact SHA rather than mixing evidence from two commits.

## 4. Attribute and line-ending checks

Inspect the rules and effective attributes:

```powershell
git -C $clone check-attr --all -- c2e/docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md
git -C $clone check-attr --all -- c2e/tests/TEST_PROTOCOL.md
git -C $clone check-attr --all -- c2e/references/C2E_Android_Librarian_Rollindex_v0.7-draft_original.zip
git -C $clone ls-files --eol c2e
```

Also enumerate every tracked C2E path ending in `.zip`, `.docx`, or `.webp`, and run `git check-attr --all` against each exact path. Do not assume that checking one ZIP proves the other binary patterns work.

Expected result:

- C2E text resources receive `text=auto` and `eol=lf` from the repository attributes.
- Their checked-out working-tree representation is LF (not CRLF or mixed).
- ZIP/DOCX/WEBP assets are treated as binary with no EOL conversion.
- The effective repository-local setting is `core.autocrlf=true`.

Record the actual output and any exceptions. If a binary extension has no tracked example in this repository, state that it was not empirically exercised.

## 5. Manifest byte-level verification

In the fresh clone, independently compare every `c2e/manifest.json` entry against the actual working-tree bytes.

For each entry:

- resolve `path` beneath `c2e/`;
- read the file as raw bytes (do not decode/re-encode it);
- calculate byte length;
- calculate SHA-256;
- compare both values with `size_bytes` and `sha256`.

Report:
- total manifest entry count;
- number matching both size and SHA-256;
- all mismatches, if any;
- whether any manifest path is missing;
- the exact target commit SHA.

Use Python's standard library only for this check. Do not normalize line endings before hashing. The point is to verify the actual checkout bytes under the tested Windows configuration.

## 6. Validator runs

Create a fresh virtual environment in the temporary clone, install the package's pinned validator requirements, and record Python and dependency versions.

```powershell
py -3 -m venv "$clone\.venv"
& "$clone\.venv\Scripts\python.exe" -m pip install -r "$clone\c2e\requirements-validator.txt"
& "$clone\.venv\Scripts\python.exe" --version
```

Run both supported invocation routes and capture the numeric exit code immediately after each command:

**Repository-root route**
```powershell
Push-Location $clone
& "$clone\.venv\Scripts\python.exe" ".\c2e\tools\validate_package.py"
$rootExit = $LASTEXITCODE
"ROOT_VALIDATOR_EXIT_CODE=$rootExit"
Pop-Location
```

**C2E-directory route**
```powershell
Push-Location "$clone\c2e"
& "$clone\.venv\Scripts\python.exe" ".\tools\validate_package.py"
$c2eExit = $LASTEXITCODE
"C2E_DIRECTORY_VALIDATOR_EXIT_CODE=$c2eExit"
Pop-Location
```

Capture complete Validator output. A PASS banner without a captured exit code is not sufficient to claim a zero exit status.

## 7. Required report

Create:

`docs/reports/CODEX_C2E_PR47_POST_REFINEMENT_VALIDATION_2026-12-30.md`

The report must include:

1. Execution date/time and timezone.
2. Exact PR #47 head SHA and clone directory.
3. Windows version, Git version, Python version, and effective `core.autocrlf` value with config origin.
4. Attribute-check results for the two text files and every tracked ZIP/DOCX/WEBP path.
5. `git ls-files --eol c2e` outcome; summarize all anomalies rather than omitting them.
6. Manifest count and exact matched/mismatched counts, with the verification method.
7. Root and C2E-directory Validator full outcomes and numeric exit codes.
8. Any checks not run and why.
9. A clear distinction among package byte integrity, line-ending behavior, structural Validator results, and Live Host behavior.

Do not paste secrets, personal information, or unrelated local paths into the report. A temporary directory may be redacted to its basename.

If all checks pass, report only the verification actually established. Do not claim Live Host behavior has been validated. G01–G25 remain unchanged; G21 remains `untested`.

If any check fails, preserve the failure output and do not attempt to silently fix the source as part of this verification task. Report the failure and stop.

If committing the report to the target PR branch is possible without rewriting or disturbing the owner's checkout, add only the report file and commit it. Otherwise return the complete report content and exact evidence in your response; do not create a separate speculative remediation.

## 8. Completion response

Return a concise summary with:

- exact tested commit SHA;
- fresh Windows clone: PASS / FAIL;
- attribute and EOL checks: PASS / FAIL / PARTIAL;
- manifest: `N/N` exact byte matches or mismatch details;
- root Validator exit code;
- C2E-directory Validator exit code;
- report path and commit SHA, if committed;
- remaining blockers.

**Do not merge PR #47.** Verification evidence must be reviewed separately before the owner decides whether to merge.

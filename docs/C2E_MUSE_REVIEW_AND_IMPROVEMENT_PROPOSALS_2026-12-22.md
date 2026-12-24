# C2E Review and Improvement Proposals — Muse

- Date: 2026-12-22
- Repository: `kishimoto-void/CLAY`
- Reviewed area: `c2e/` on `main`, plus PR #1–#3 status
- Author role: Muse review input for owner + ChatGPT/Codex audit
- Status: **Proposals only. Nothing in this document is implemented by this PR.**
- Final decision authority: repository owner

This document is placed under `docs/`, not inside `c2e/`, because `c2e/manifest.json`
is an inventory of the C2E package and the validator checks for unlisted package
files. Adding a review file inside `c2e/` without regenerating the manifest
would make the package inventory inconsistent.

## 1. Executive summary

C2E is currently best described as a **conceptual design draft with strong
boundary discipline and structural validation, but without behavioral
validation of the current incremental revision**.

Strengths worth preserving:

- Unresolved information is not silently completed.
- Responsibility, authority, influence, ownership, and handoff are separated.
- Persona Core, Axis, Rollindex, memory, context carryover, and Afterglow are
  not collapsed into one concept.
- Optional elements are not automatically made mandatory.
- Android Librarian is treated as a provisional example, not as the universal
  C2E template.
- Structural PASS is explicitly not presented as Live Host behavior PASS.

Main risks:

1. The repository now contains both an expanded `c2e/` tree on `main` and an
   open PR #3 that adds the distribution ZIP under uppercase `C2E/`. The
   relationship between the expanded tree, the ZIP archive, and the canonical
   source is not yet stated in one place.
2. `c2e/` has no `README.md`; the entry point is
   `README_CHATGPT_START_HERE.md`, which is clear for ChatGPT-oriented review
   but less discoverable for a general repository visitor or another Host.
3. The compact Host route is still about 126 KB across five files. That is
   much better than reading everything, but still heavy for routine use.
4. Android Librarian still has no configured formal Axis set. Candidate
   dimensions exist, but Axis interaction remains unvalidated.
5. Layer A1/A2/B/C terminology from the C2E Design Brief is not mapped into
   the package. Inside the package, `A1` and `A2` already appear as optical
   formula labels, so importing A1/A2 constraint layers without a terminology
   map would create a collision.
6. The CLAY–C2E connection is intentionally deferred, especially user
   tailoring. That deferral is reasonable, but the interface boundary should
   be recorded before either side grows a second user model.
7. Historical references dominate package size: about 9.79 MB of the roughly
   10.21 MB package is under `references/`, including nested ZIP archives.
   Provenance is valuable, but Host-facing distribution should be separable.

## 2. Checked state

### 2.1 Repository and PR state at review time

| Item | Observed state |
|---|---|
| PR #1 license alignment | Merged |
| PR #2 Codex + Muse collaboration MD | Merged; `docs/CODEX_MUSE_COLLABORATION.md` exists on `main` |
| PR #3 C2E distribution ZIP | Open; adds `C2E/C2E_v0.9_Strict_QA_Incremental_2026-12-15.zip` |
| `main` C2E tree | Lowercase `c2e/` exists and contains the expanded package |
| `c2e/README.md` | Not present |
| C2E package version | `0.9-draft`, incremental working revision dated 2026-12-15 |
| Live Host behavior for incremental revision | Not executed according to Active Map / validation notes |
| Structural validation | Recorded PASS in package validation notes; not rerun in this review |

### 2.2 Package composition

Observed from the expanded package inventory:

- 84 files including `manifest.json`
- 49 Markdown files, 14 YAML files, 8 text files, 6 nested ZIP files,
  5 JSON files, 1 Python validator, 1 DOCX reference
- Total expanded size: about 10.21 MB
- `references/`: about 9.79 MB, roughly 96% of expanded size
- Compact Host route named in `README_CHATGPT_START_HERE.md`: about 126 KB
  across Active Map, Host Execution Brief, Boundary Specification,
  PersonaCore Test Seed, and Rollindex YAML
- Canonical design sources listed in Active Map: about 124 KB across nine
  documents

### 2.3 Design / specification / implementation / observation separation

| Area | Current classification |
|---|---|
| C2E design philosophy | Design concept / draft specification |
| Boundary Specification | Draft generic specification |
| Persona Core | Design guidance plus provisional Test Seed; not a finalized Persona Core |
| Axis model | Configurable model; Android Librarian formal Axis set not configured |
| Rollindex | Active expression-resource data for Android Librarian example; not an executable runtime |
| Schemas | Implemented structural schemas for Rollindex, Axis vocabulary, boundary records |
| Validator | Implemented structural/package validator |
| Synthetic tests | Test data / scenarios; not live execution evidence |
| Live Host tests | Pilot plan exists; incremental revision results not recorded |
| Afterglow | Hypothesis / explanatory concept; persistence not established |
| CLAY integration | Deferred boundary question; no implemented interface found in `c2e/` |
| Cross-Host behavior | Unverified |

## 3. Proposals

Each proposal is in **提案中** state. “合意前実施” means whether Codex or
Muse may implement it before owner + ChatGPT/Codex audit agreement.

### C2E-MUSE-20261222-01 — Declare the canonical C2E source and archive relationship

- 対象ファイル／範囲: repository root README, `c2e/README_CHATGPT_START_HERE.md`,
  `c2e/C2E_ACTIVE_MAP_2026-12-14.md`, PR #3
- 現在の問題: `main` has expanded lowercase `c2e/`; PR #3 adds uppercase
  `C2E/*.zip`. A reader cannot tell from one place which is canonical,
  which is distribution archive, and whether both should be maintained.
- 根拠: PR #3 is open while `c2e/` already exists on `main`; Active Map calls
  `C2E_v0.9_Strict_QA_Review_Integrated/` the working baseline, but the
  repository path is now `c2e/`.
- 改善理由（整合性・合理性）: Canonical source ambiguity causes duplicate
  edits, stale ZIPs, and review disagreement about what was actually changed.
- 具体案: Add a short “C2E location and authority” note stating one of:
  expanded `c2e/` is canonical and ZIP is release/archive snapshot; or ZIP is
  distribution artifact generated from `c2e/`; or ZIP is historical only.
  Also state case sensitivity expectation for `c2e/` vs `C2E/`.
- 期待効果: Reviewers and Hosts stop treating archive and source as peers.
- 副作用・デメリット: Requires an owner decision; a wrong declaration would
  need correction.
- 実装コスト: Low, documentation only after decision.
- 優先度: High
- 状態: 提案中
- 合意前実施: No. Owner approval required because this defines canonical source.

### C2E-MUSE-20261222-02 — Add a thin `c2e/README.md` entry point

- 対象ファイル／範囲: new `c2e/README.md`; links to existing entry documents
- 現在の問題: There is no `c2e/README.md`. The practical entry is
  `README_CHATGPT_START_HERE.md`, whose name signals ChatGPT-first use.
- 根拠: Directory listing shows no `c2e/README.md`; README start file says
  Host target is ChatGPT-facing and other Hosts may interpret differently.
- 改善理由（整合性・合理性）: Repository navigation should not require
  knowing the review history. A thin README can route humans, ChatGPT/Codex,
  Muse, and other Hosts without becoming a second specification.
- 具体案: Add a short README with: what C2E is/is not, current status,
  canonical source note, compact reading route, design-change route,
  validation command, and “structural PASS is not behavior PASS.”
  Do not copy detailed rules into it.
- 期待効果: Lower entry cost; fewer accidental full-package reads.
- 副作用・デメリット: Another entry document could drift if it duplicates
  rules. Keep it as routing only and regenerate `manifest.json` if added
  inside the package.
- 実装コスト: Low.
- 優先度: High
- 状態: 提案中
- 合意前実施: Documentation-only routing may be done after audit agreement;
  manifest regeneration must be included.

### C2E-MUSE-20261222-03 — Map Design Brief Layer A1/A2/B/C to package terminology, or rename one side

- 対象ファイル／範囲: C2E Design Brief, `c2e/docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md`,
  `c2e/docs/C2E_HOST_EXECUTION_BRIEF_v0.1-draft.md`,
  `c2e/docs/PERSONALITY_ENGINEERING_OPTICAL_REFLECTION_MODEL_v0.2-draft.md`
- 現在の問題: The Design Brief uses Layer A1/A2/B/C for constraint layers.
  The package does not define those layers, and `A1`/`A2` already label
  optical formula concepts.
- 根拠: Search of active package documents found A1/A2 as optical labels,
  not as constraint-layer definitions; Host Execution Brief instead states
  Host/system/developer/platform/user instruction precedence in prose.
- 改善理由（整合性・合理性）: Same labels with different meanings are a
  predictable Host confusion source, especially across ChatGPT and Muse.
- 具体案: Either add a terminology map table
  “Brief A1 = …; Brief A2 = …; Brief B = …; Brief C = …; optical A1/A2 are
  unrelated formula labels”, or rename Brief layers to non-colliding names.
  Do not import the whole layer system until its authority is decided.
- 期待効果: Cross-document review becomes unambiguous.
- 副作用・デメリット: A map could accidentally promote Brief summary above
  package canonical sources. Mark Brief as summary unless owner decides
  otherwise.
- 実装コスト: Low to medium, depending on owner decision.
- 優先度: High
- 状態: 提案中
- 合意前実施: No for normative layer adoption. A purely descriptive
  collision warning may be added after audit agreement.

### C2E-MUSE-20261222-04 — Run the smallest controlled Live Host comparison before adding design surface

- 対象ファイル／範囲: `c2e/tests/LIVE_HOST_MINIMAL_TESTS_2026-12-14.md`,
  `c2e/tests/TEST_PROTOCOL.md`, future result records
- 現在の問題: The incremental revision has structural validation and a Live
  Host pilot plan, but no recorded Live Host results for that revision.
- 根拠: Active Map says Live Host behavior not yet executed for the
  2026-12-15 incremental revision; improvement decisions already propose
  baseline / brief / full-package comparison.
- 改善理由（整合性・合理性）: More specification before behavior evidence
  increases self-monitoring burden without proving character emergence.
- 具体案: Run LT-01–LT-08 under three conditions where feasible:
  Host only, compact brief route, full active package. Keep prompts,
  expected criteria, and evaluator rubric separate. Record Host, date,
  context isolation, memory state, and failures without converting one run
  into a personality ranking.
- 期待効果: Shows whether the brief helps, whether full package over-constrains,
  and which failures are Host-specific.
- 副作用・デメリット: Uses time/tokens; results remain observational, not proof.
- 実装コスト: Medium operational cost, low code cost.
- 優先度: High
- 状態: 提案中
- 合意前実施: Test execution needs owner agreement on Hosts and token budget.

### C2E-MUSE-20261222-05 — Configure exactly one provisional Axis candidate for observation, or explicitly keep zero-Axis mode

- 対象ファイル／範囲: `c2e/data/Android_Librarian_PersonaCore_TestSeed_v0.6.yaml`,
  `c2e/docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md`,
  `c2e/docs/PERSONA_CORE_DEVELOPMENT_v0.5-draft.md`
- 現在の問題: Candidate dimensions exist, but no formal Axis is configured.
  Therefore Axis interaction, asymmetry, and observability cues cannot be
  evaluated as behavior.
- 根拠: README, Active Map, Persona Core notes, and improvement decisions all
  state that the formal Axis set/count/weights are not finalized.
- 改善理由（整合性・合理性）: A single explicit provisional Axis is the
  smallest testable step; alternatively, declaring zero-Axis mode as the
  current intended mode prevents reviewers from treating absence as a defect.
- 具体案: Owner chooses one path:
  A) configure one candidate Axis with qualitative support/counter cues and
  boundary notes; or B) record “current Android Librarian mode is Core-anchor
  qualitative mode with zero configured Axes” in Active Map and Host Brief.
  Do not add numeric weights by default.
- 期待効果: Makes the next test interpretable.
- 副作用・デメリット: One Axis may overfit the character if treated as final.
  Mark provisional and reversible.
- 実装コスト: Low to medium.
- 優先度: High
- 状態: 提案中
- 合意前実施: No. Character design decision requires owner approval.

### C2E-MUSE-20261222-06 — Reduce routine Host load with a measured brief budget

- 対象ファイル／範囲: `c2e/README_CHATGPT_START_HERE.md`,
  `c2e/docs/C2E_HOST_EXECUTION_BRIEF_v0.1-draft.md`,
  `c2e/data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml`
- 現在の問題: The compact route is about 126 KB. Rollindex YAML alone is
  about 73 KB and Test Seed about 24 KB.
- 根拠: File sizes in the expanded package; Host Brief is derived and compact,
  but routine route still includes full data files.
- 改善理由（整合性・合理性）: Heavy routine loading can increase
  self-monitoring, status-label narration, and token cost, especially when
  Muse tokens are being conserved.
- 具体案: Define loading tiers with byte/token budgets:
  Tier 0 brief only; Tier 1 brief + Test Seed anchors; Tier 2 full active
  package for design changes. Measure which Rollindex sections affect
  ordinary conversation and reference the rest instead of loading by default.
  Do not delete canonical detail.
- 期待効果: Faster Host startup and clearer test conditions.
- 副作用・デメリット: Too-thin brief may omit boundaries. Tier definitions
  must state when escalation to canonical sources is required.
- 実装コスト: Medium.
- 優先度: Medium-high
- 状態: 提案中
- 合意前実施: Measurement and proposal table may be prepared after audit;
  changing default loading route needs owner agreement.

### C2E-MUSE-20261222-07 — Separate Host-facing distribution from historical archive

- 対象ファイル／範囲: `c2e/references/`, distribution ZIP generation,
  `c2e/manifest.json`
- 現在の問題: Historical references and nested ZIPs dominate package size.
- 根拠: `references/` is about 9.79 MB of about 10.21 MB expanded package;
  six nested ZIP archives are preserved.
- 改善理由（整合性・合理性）: Provenance and routine Host use have different
  needs. Mixing them makes every distribution carry review history.
- 具体案: Keep complete archive for provenance. Define a lightweight
  Host-facing distribution containing Active Map, Host Brief, canonical docs,
  active data, schemas, validator, and test protocol. State exclusions
  explicitly; do not delete historical material.
- 期待効果: Smaller downloads, less accidental reading of obsolete material.
- 副作用・デメリット: Two distributions can drift unless generated from one
  canonical tree with a manifest.
- 実装コスト: Medium.
- 優先度: Medium
- 状態: 提案中
- 合意前実施: No deletion or restructuring before owner agreement.

### C2E-MUSE-20261222-08 — Record the CLAY–C2E interface boundary before implementing user tailoring

- 対象ファイル／範囲: CLAY personalization docs, `c2e/docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md`,
  improvement decisions
- 現在の問題: C2E user tailoring is deferred until CLAY responsibility is
  clarified, but no interface record was found in `c2e/`.
- 根拠: `C2E_IMPROVEMENT_DECISIONS_2026-12-15.md` holds User Tailoring
  contract as deferred pending CLAY division of responsibility.
- 改善理由（整合性・合理性）: Without a boundary record, CLAY profile
  hypotheses and C2E persona preferences can become two competing user models.
- 具体案: Add a one-page boundary note: CLAY owns user-context hypotheses and
  permission boundaries; C2E owns character/concierge expression and persona
  responsibilities; neither silently writes the other's canonical state;
  handoff fields are explicit and optional. Mark as draft until owner confirms.
- 期待効果: Prevents duplicate preference memory and authority confusion.
- 副作用・デメリット: Premature interface design could freeze a still-fluid
  relationship. Keep it minimal and revisable.
- 実装コスト: Low documentation, medium design agreement.
- 優先度: Medium-high
- 状態: 提案中
- 合意前実施: No normative interface adoption before owner agreement.

### C2E-MUSE-20261222-09 — Clarify Rollindex schema rigidity versus architecture neutrality

- 対象ファイル／範囲: `c2e/schemas/rollindex_structural_schema_v0.8.json`,
  `c2e/docs/ROLLINDEX_LAYERED_SPEC_v0.7-draft.md`,
  `c2e/docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md`
- 現在の問題: Axis and Boundary schemas are flexible with no required field
  set, while Rollindex schema requires many top-level sections. That may be
  correct for the Android Librarian instance, but readers may mistake it for
  a universal C2E architecture mandate.
- 根拠: Rollindex schema required list includes metadata, responsibility,
  cross-axis model, optical model, afterglow, topic interest, language style,
  conversation flow, gears, phrase, speech features, processing architecture,
  layers, policy modes, drift monitor, host safety boundary, loading contract,
  persona judgement contract, response scope, memory isolation, and boundary
  contract. Active Map already warns it is not a universal mandate.
- 改善理由（整合性・合理性）: The warning exists, but schema shape still
  communicates obligation more strongly than prose.
- 具体案: Rename or annotate schema scope as “Android Librarian Rollindex
  instance schema” in README/Active Map/schema title, and consider a separate
  minimal generic Rollindex schema only if a second character needs it.
  Do not weaken the current instance schema merely for symmetry.
- 期待効果: Preserves optionality without losing structural checks.
- 副作用・デメリット: Adding another schema now could be premature complexity.
- 実装コスト: Low for annotation; medium for new schema.
- 優先度: Medium
- 状態: 提案中
- 合意前実施: Annotation after audit agreement; schema changes need owner approval.

### C2E-MUSE-20261222-10 — Add designer-confirmation pass for reviewer-provisional identity labels

- 対象ファイル／範囲: `c2e/data/Android_Librarian_PersonaCore_TestSeed_v0.6.yaml`,
  Android Librarian persona design documents outside the package
- 現在の問題: Identity information-status labels are reviewer-provisional, not
  designer-confirmed. Female-form is recorded in Test Seed concept, while
  later persona design discussion treats female-form as provisional and warns
  not to infer appearance, voice, clothing, or personality from it.
- 根拠: Active Map and Test Seed state reviewer-provisional classification;
  Host Brief does not state appearance/voice/clothing constraints.
- 改善理由（整合性・合理性）: Hosts may convert provisional labels or
  female-form into fixed character facts.
- 具体案: Owner reviews only consequential identity labels: name, origin,
  world, female-form status, subjective emotion claims, sensory capability,
  complex/preferences if any. Record confirmed / provisional / undecided /
  intentionally undefined per item. Add explicit non-inference note for
  appearance, height, voice, clothing, and gendered personality traits unless
  separately decided.
- 期待効果: Reduces unsupported completion in Live Host tests.
- 副作用・デメリット: Requires owner design time; do not force decisions on
  intentionally open items.
- 実装コスト: Low documentation after owner decisions.
- 優先度: Medium-high
- 状態: 提案中
- 合意前実施: No. Designer confirmation required.

### C2E-MUSE-20261222-11 — Make validation status reproducible from the repository root

- 対象ファイル／範囲: `c2e/tools/validate_package.py`,
  `c2e/requirements-validator.txt`, repository README / `c2e/README.md`
- 現在の問題: Validation instructions assume running from package directory.
  Repository visitors may not know dependency installation, expected PASS
  scope, or that adding files inside `c2e/` requires manifest regeneration.
- 根拠: README start file gives package-directory command; manifest checks
  include unlisted files.
- 改善理由（整合性・合理性）: Reproducible validation prevents false
  confidence and accidental manifest breakage.
- 具体案: Document exact commands from repository root and package directory,
  dependency note, expected output class, and manifest regeneration rule.
  Consider CI only after owner agrees; do not add automation silently.
- 期待効果: Codex/ChatGPT/Muse can verify the same state.
- 副作用・デメリット: CI would add maintenance and possible false failures
  from historical files if scope is wrong.
- 実装コスト: Low documentation; medium CI.
- 優先度: Medium
- 状態: 提案中
- 合意前実施: Documentation after audit agreement; CI needs owner approval.

### C2E-MUSE-20261222-12 — Keep Afterglow and optical formulas explicitly non-operational until falsifiable tests exist

- 対象ファイル／範囲: optical model, Rollindex spec, test protocol
- 現在の問題: Afterglow and optical vocabulary are useful design language,
  but can be over-read as implemented state or calibrated computation.
- 根拠: Package documents already label optical model optional/non-normative
  and Afterglow as hypothesis; improvement decisions hold Afterglow mechanism.
- 改善理由（整合性・合理性）: Preserving the distinction protects the
  design from unfalsifiable claims while keeping creative vocabulary.
- 具体案: In future summaries, always pair Afterglow/optical terms with
  evidence class: design metaphor, observation prompt, or tested behavior.
  Add a falsification note: what observation would count against a distinct
  Afterglow effect beyond context carryover or priming.
- 期待効果: Sharper tests and fewer inflated claims.
- 副作用・デメリット: Extra labels could make conversation meta-heavy if
  Hosts narrate them; keep labels in design/test docs, not ordinary replies.
- 実装コスト: Low.
- 優先度: Medium
- 状態: 提案中
- 合意前実施: Documentation clarification after audit agreement.

## 4. Suggested audit order for ChatGPT/Codex

1. Decide canonical source vs ZIP archive relationship (01).
2. Decide whether Layer A1/A2/B/C enters the package or is renamed (03).
3. Decide zero-Axis mode vs one provisional Axis (05).
4. Confirm identity labels that affect tests (10).
5. Run controlled Live Host comparison (04).
6. Only then simplify loading/distribution (06, 07) and CLAY interface (08).

## 5. Unverified / not checked

- Validator was not rerun in this review; recorded PASS was treated as package
  evidence, not independently reproduced here.
- Live Host behavior, cross-Host equivalence, personality naturalness, and
  Afterglow persistence remain unverified.
- Nested historical ZIP contents were not treated as active specification.
- DOCX reference content was not used as canonical evidence.
- No architecture, schema, data, or implementation change is proposed as
  already agreed. All items above require audit and owner decision where noted.

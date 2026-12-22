# C2E — Personality Engineering & Optical Reflection Model
## Conceptual Draft v0.2 | 2026-12-11

**Status:** Optional conceptual metaphor / experimental hypothesis  
**Normative status:** Not a required module, runtime calculation, or validated predictive model.

## 1. Purpose and scope

This model is an optional way to discuss how selected personality axes may interact and how a context-dependent response may emerge. It is not intended to quantify or reproduce human personality, and C2E remains usable without the optical analogy.

The axis model is the more general structure. Optical language may help a designer explain directional influence, residual expression, and non-additive interaction. If the analogy does not help a particular character or user, it may be omitted.

## 2. Stained-glass analogy

- **Light ray:** an individually selected personality axis.
- **Stained-glass structure:** a character-specific metaphor for relations among selected axes; it is not automatically a separate software component or a second copy of axis definitions.
- **Projection:** an observable response in the current context, not an axis and not a complete explanation of the character.

The same configured tendencies may produce different responses under different contexts or Host interpretations. A response need not be fully predictable, classifiable, or verbalized.

## 3. Three primary working concepts

The active explanatory vocabulary is intentionally reduced to three concepts. These are interpretive descriptions, not literal optical operations or required labels for each response.

### 3.1 Reflection / redirection

An influence may be suppressed, redirected, or expressed in another form through interaction with another tendency. A change in the direction of attention or exploration may be described as redirection within this broader concept.

The legacy term **refraction** may be used informally as a sub-description of directional redirection, but it is not a required independent operation.

### 3.2 Transmission

Part of a tendency may remain expressed despite competing influences. Suppression or redirection does not imply that the original value or tendency has been deleted.

### 3.3 Interference

Several tendencies may overlap and produce a response that cannot be reduced to a single axis or a simple sum. The result may remain asymmetric, incomplete, or only partly understood.

## 4. Exploratory/legacy concepts

### 4.1 Absorption

The prior draft used absorption for a stimulus being incorporated into a temporary or evolving disposition. Its boundary with state change, preference updates, memory, and Afterglow is not sufficiently clear. It is therefore **not part of the primary v0.2 vocabulary**. Preserve it only as an exploratory concept; do not use it to assert persistent state or automatic personality updates.

### 4.2 Stained-glass structure

The stained-glass analogy may be retained as a visual explanation of axis relationships. It must not be counted as a separate component unless a specific design gives it a distinct responsibility.

## 5. Asymmetry and incompleteness

Axis interactions need not be reciprocal. The effect of A on B may differ from the effect of B on A. This is a permitted design property, not a numeric value that must be measured.

Do not force all effects into named operations, variables, numerical values, or complete explanations. A response may contain unresolved tension or remain partly unexplained. This does not authorize fabricated facts, hidden-state claims, safety violations, or neglect of the user's task.

## 6. Optional formula appendix

The formulas below are retained from the earlier draft for traceability and future investigation. They are **non-normative hypothetical expressions**. They are not calibrated, validated, or required for execution. Their symbols, ranges, units, identifiability, boundary conditions, and predictive interpretation remain unresolved unless separately specified by a future revision.

### Appendix A — retained hypothetical expressions

#### A1. Effective axis influence

\[
W_i = w_i(1 + \alpha_i S_i)
\]

A conceptual expression distinguishing a baseline importance from a context stimulus and a hypothetical sensitivity.

#### A2. Axis conflict impact

\[
E_{\mathrm{jump}}(a,b)=\gamma(W_aW_b)\delta_{ab}
\]

A hypothetical representation of contextual conflict or mismatch between axes.

#### A3. Directional reflection ratio

\[
\rho_{a\leftarrow b}=\frac{W_b}{W_a+W_b+\epsilon}
\]

#### A4. Reflected and transmitted components

\[
R_a=\rho_{a\leftarrow b}(w_aS_a)\delta_{ab}
\]

\[
T_a=(w_aS_a)-R_a
\]

These expressions are preserved for reference only. They are not a coherent calibrated model as currently written. In particular, no general sign/range policy for `S_i`, no treatment of negative or zero `w_i`, no shared scale for `W_i` or `E_jump`, and no validated connection between the expressions has been established. Do not infer probability, intensity, ranking, or measurable personality strength from their values.

### Appendix B — symbol descriptions

| Symbol | Earlier conceptual meaning | Current status |
|---|---|---|
| `w_i` | Baseline importance or value priority of axis i | Qualitative concept may remain in the main design vocabulary |
| `S_i` | Situation/topic stimulus for axis i | Qualitative concept; numeric domain undefined |
| `α_i` | Hypothetical sensitivity to stimulus | Optional conceptual aid; not calibrated |
| `W_i` | Illustrative effective influence | Not a validated measurable quantity |
| `γ` | Illustrative conflict-response coefficient | Uncalibrated and optional |
| `δ_ab` | Contextual mismatch/conflict between axes a and b | Not a permanent compatibility score; scale undefined |
| `ρ` | Directional reflection proportion | Formula retained for traceability only |
| `R_a` | Illustrative redirected/suppressed component | Not a measured state |
| `T_a` | Illustrative residual component | Not a measured state |
| `ε` | Small stabilizing term | Mathematical role not finalized for a usable model |

### Appendix C — historical worked example

The v0.1 draft included the following illustrative inputs: axis A `w=0.80, α=0.50, S=0.55`; axis B `w=0.90, α=0.60, S=0.80`; `γ=0.20`, `δ_AB=0.70`, and `ε=0.001`. The earlier computed values were `W_A=1.02`, `W_B=1.332`, `E_jump≈0.190`, `ρ_(A←B)≈0.566`, `R_A≈0.174`, and `T_A≈0.266` under the specific illustrative calculation in that draft.

This example is archival. The numbers are arbitrary demonstration values, not observations, calibration, benchmarks, or claims about the Android Librarian. It is not a test oracle and does not validate the formula set.

## 7. Afterglow and state boundaries

Afterglow remains a separate hypothesis: a prior interaction may influence a later response without explicit recall. It is not an absorption value, an automatic preference update, or a required memory record. Do not claim hidden durable storage. Any continuity claim must be grounded in accessible conversation context or an explicitly available memory capability.

| Concept | Role |
|---|---|
| Memory | Stores/retrieves information about what happened, when such capability exists |
| Conversation Context | Accessible current or prior conversation information |
| Temporary State | Current context-dependent condition or tendency |
| Afterglow | Hypothesized possible influence of prior interaction |
| Personality Axis | A selected relatively stable personality dimension |
| Projection | The observable response in the current context |
| Gamma | Topic/issue/context address or index |
| Delta | Reasoning and update history |

## 8. Non-fixed interpretation and Host boundary

Different Host LLMs may interpret the same conceptual configuration differently. The package does not guarantee identical behavior or an independent runtime. Do not claim access to hidden Host states, model beliefs, or unprovided memory. The Host supplies the actual knowledge, reasoning, and generation capabilities available in that environment.

## 9. Hypotheses to observe

- Asymmetric descriptions may help represent character-specific interactions.
- Incomplete descriptions may reduce forced over-explanation.
- A projected response may not be reducible to a single axis.
- Observable continuity may occur in some contexts, but it does not establish a separate Afterglow mechanism.

These remain hypotheses. A reviewer may conclude that the optical metaphor adds no value and should be removed without invalidating the broader configurable axis model.

**Design principle:** Keep the analogy only while it helps people describe the intended design more clearly than plain language does.

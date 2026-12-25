# C2E Personalization Engine — Design Proposal
## v0.1-draft | 2026-12-25

**Status:** Independent future-capability proposal; non-normative and not implemented.  
**Scope:** A reusable personalization capability for C2E-based concierge/persona experiences.  
**Relationship to C2E v0.9-draft:** This document does not revise or supersede the current C2E design sources. Adoption requires separate review and an explicit decision.

---

## 1. Executive summary

This proposal introduces the **C2E Personalization Engine** as an optional, cross-cutting capability that helps a Host LLM adapt its service to a user while preserving uncertainty.

The initial conceptual model combines three distinct approaches:

1. **Bayesian updating** — revises longer-term hypotheses about user preferences and tendencies as new evidence arrives.
2. **Fuzzy logic** — represents the degree to which the current context fits one or more qualitative states, such as a preference for a concise or exploratory response.
3. **Dempster–Shafer evidence theory** — represents the support provided by available evidence, the range of plausible conclusions, and evidence that remains uncommitted or unknown.

These approaches do not measure the same thing and must not be collapsed into a single confidence score.

The proposed implementation is hybrid:
- The Host LLM interprets natural language, understands the user's immediate purpose, asks useful and proportionate questions, and generates the actual response.
- A code-based engine performs explicit calculations, tracks evidence provenance and dependencies, and returns structured assessments.
- The Host remains the owner of the canonical User Context, currently managed as Markdown. The engine does not create a competing persistent user profile.

The proposal is intended to be useful across different C2E personas, not only one character. It is a capability candidate, not a test module, persona definition, or mandatory architectural layer.

## 2. Position within C2E

### 2.1 Proposed role

The Personalization Engine is a **cross-persona personalization capability**. It may support a concierge, librarian, assistant, or other persona configured through C2E.

Its purpose is to help the Host distinguish:
- relatively stable user tendencies from one-time behavior;
- long-term preference hypotheses from the user's current needs;
- evidence-supported conclusions from assumptions;
- a useful question from unnecessary profile collection;
- a temporary context shift from a durable preference change.

The engine may influence how the Host tailors a response, but it does not own the persona's identity, values, or expression style.

### 2.2 What it is not

It is not:
- a test module (tests belong under `c2e/tests/`);
- a new Persona Core or Personality Axis;
- a Rollindex or expression-generation system;
- a replacement for the Host LLM's reasoning or language understanding;
- an independent owner of persistent User Context;
- a clinical, psychological diagnostic, or decision-making authority;
- a requirement that every C2E implementation must adopt.

### 2.3 Optional capability, not a fixed software boundary

C2E's existing design philosophy treats responsibility boundaries as conceptual contracts rather than mandatory physical modules. The Personalization Engine should follow the same rule.

The name identifies a coherent responsibility. An implementation may combine it with other components, split it into services, delegate parts to the Host, or omit it if it does not provide observable value.

## 3. Design goals

1. **Personalize without overgeneralizing.** A single request or exception should not automatically rewrite a long-term preference.
2. **Preserve uncertainty.** Unknown, conflicting, and weakly supported information must remain distinguishable from established information.
3. **Respect the immediate request.** A current instruction such as "just give me the result" takes precedence over a general tendency to enjoy detailed exploration for that response.
4. **Make evidence traceable.** Every proposed update should be linked to its source, time, scope, and dependency on other evidence.
5. **Ask for context only when useful.** Questions should serve the user's current goal, be proportionate, and allow the user to decline.
6. **Separate interpretation from calculation.** The LLM handles semantic understanding; code handles repeatable mathematical operations and explicit bookkeeping.
7. **Remain Host-portable in principle.** Do not assume identical behavior across different Host LLMs or environments.
8. **Keep the design empirically defeasible.** Retain, simplify, replace, or remove a theory or component if tests show that it adds no practical value.

## 4. Three-theory model

The three theories have different objects of representation. Their values are not interchangeable.

### 4.1 Bayesian updating — longer-term hypotheses

**Question addressed:** Given prior assumptions and new evidence, how should a longer-term hypothesis about a user's tendencies be revised?

Possible hypotheses include:
- the user generally appreciates structural explanations;
- the user often welcomes exploratory discussion;
- the user tends to prefer concise answers for routine tasks.

A Bayesian model updates a hypothesis using a prior and an explicit likelihood model. The result is conditional on those modelling choices and the evidence supplied; it is not a direct measurement of the user's identity or an unquestionable fact.

Important rules:
- Model tendencies with their relevant conditions and scope.
- Preserve exceptions instead of treating every exception as proof that the previous tendency was false.
- Give explicit user corrections strong and appropriately scoped treatment.
- Do not treat repeated paraphrases of the same underlying statement as independent evidence.
- Avoid numeric updating until priors, likelihoods, and evidence dependence have been specified and tested.

A current request can differ from a longer-term tendency without contradicting it. For example, a user who generally enjoys detailed discussion may still request a one-line answer today.

### 4.2 Fuzzy logic — current context and degrees of fit

**Question addressed:** To what degree does the current context fit a qualitative state or description?

Examples include:
- the current request has a strong fit with "brief answer preferred";
- the conversation currently has a moderate fit with "exploratory discussion";
- the user has explicitly asked for a calm, low-demand interaction in this turn.

A fuzzy membership value represents a degree of membership or fit under a defined membership function. It is **not a probability** that the user secretly feels or wants something. A membership value also does not itself create randomness or variation.

Rules:
- Define the meaning and scope of each fuzzy set before assigning values.
- Prefer observable conversational signals and explicit instructions over claims about hidden emotions or mental states.
- Treat state estimates as temporary and context-bound unless a separate update rule says otherwise.
- Do not promote a fuzzy state directly into a stable user preference.
- If response variation is desired, define a separate, testable Host-side selection policy that uses the fuzzy state. Do not imply that fuzzy logic alone generates varied responses.

Numerical membership functions are optional during early design. Qualitative labels may be more honest until a useful operational scale can be justified.

### 4.3 Dempster–Shafer theory — evidence support and remaining ignorance

**Question addressed:** What conclusions are supported by the available evidence, how wide is the plausible range, and what remains uncommitted?

Dempster–Shafer theory can represent evidence assigned to sets of hypotheses and distinguish belief from plausibility. The interval between them can express unresolved uncertainty; mass may also remain assigned to the full frame of discernment rather than being forced onto a specific conclusion.

Rules:
- Define the frame of discernment for each assessment.
- Keep source identity, provenance, reliability assumptions, and dependency relationships visible.
- Do not combine evidence as independent when it derives from the same original statement or source.
- Surface conflict rather than hiding it through an unexplained average.
- Treat combination rules and source assumptions as explicit design choices.
- Do not assume the theory automatically prevents certainty. Any policy that withholds full certainty for unverified user-preference hypotheses must be stated as an operational rule, not attributed to the mathematics alone.

D-S output is an evidence assessment, not a personality score and not a replacement for Bayesian posterior probability.

### 4.4 Separation of meanings

| Approach | Main object | Typical result | Must not be interpreted as |
|---|---|---|---|
| Bayesian | A defined hypothesis over evidence | Updated probability conditional on a model | Objective certainty or identity |
| Fuzzy | Fit with a qualitative concept in a context | Membership degree | Probability or hidden-state detection |
| Dempster–Shafer | Evidence assigned across a hypothesis frame | Belief, plausibility, and uncommitted mass | A single ordinary confidence score |

No conversion between these outputs should be introduced merely to make the architecture look uniform.

## 5. Proposed responsibility and information flow

The following is a conceptual handoff, not a mandatory serial execution pipeline.

1. The user communicates with the Host LLM.
2. The Host interprets the request and identifies any observation that may be relevant to personalization.
3. When appropriate, the Host creates a structured evidence candidate containing the original observation, its interpretation, source, time, scope, and dependency information.
4. The Personalization Engine evaluates the candidate using the relevant theory-specific processes:
   - Bayesian hypothesis update;
   - fuzzy assessment of the current context;
   - D-S evidence support and ignorance assessment.
5. The engine returns a structured assessment, including limitations, provenance, unresolved questions, and any proposed User Context update.
6. The Host decides whether and how to use the assessment in the current response.
7. If persistence is appropriate and authorized, the Host manages the canonical User Context Markdown update.

Not every turn needs all three processes. A straightforward request may need no personalization calculation at all.

### 5.1 Conceptual architecture

```text
User
  |
  v
Host LLM
  |-- semantic interpretation
  |-- concierge questions and response generation
  |-- User Context Markdown ownership
  |
  | structured evidence candidate / current context
  v
C2E Personalization Engine (optional capability)
  |-- provenance and dependency handling
  |-- Bayesian long-term hypothesis updater
  |-- Fuzzy current-context estimator
  |-- D-S evidence-support assessor
  |
  | structured assessment / update proposal
  v
Host LLM
  |-- decide whether it is relevant to this turn
  |-- answer, ask, or refrain from asking
  |-- decide whether a User Context update is authorized
  v
User
```

## 6. Information ownership and persistence

### 6.1 Host-owned User Context

The Host LLM remains responsible for the canonical User Context, currently maintained in Markdown.

The engine may:
- read the relevant context supplied by the Host;
- calculate derived values for the current operation;
- return a proposed update or structured patch;
- explain what evidence supports or weakens a proposed change.

The engine must not:
- maintain a competing canonical user profile;
- silently write persistent user information;
- claim to remember data that the Host has not supplied or retained;
- turn a temporary conversational state into a permanent trait without an explicit update basis.

If cross-session calculations require retained state, that state must be supplied or persisted through the Host-owned context mechanism. Any serialized numerical fields must have clear definitions, provenance, versioning, and user-facing meaning.

### 6.2 Consent and sensitive information

Personalization is not a justification for collecting everything a user says.

- Ask only for information that materially improves the current service.
- Make questions voluntary and explain their practical purpose when needed.
- Do not persist sensitive information by default.
- Require an appropriate explicit basis before proposing retention of sensitive information.
- Keep health-related information outside clinical interpretation, diagnosis, treatment, and medical decision-making. Where appropriate, the Host may provide general information and ordinary options while deferring clinical questions to the user's qualified professional.

A user's choice not to answer must not degrade basic service or trigger repeated questioning.

## 7. Boundaries with other C2E responsibilities

| C2E responsibility | Relationship to Personalization Engine |
|---|---|
| Persona Core | Defines persona identity, values, motivations, and stable character tendencies; not rewritten by user observations |
| Personality Axis | Describes selected dimensions of a persona; not a substitute for user-preference hypotheses |
| Rollindex | Supports how the persona expresses itself; does not own user facts or determine the persona's identity |
| Host LLM | Interprets language, decides conversational action, generates responses, and manages User Context |
| User Context | Canonical user-specific information owned and maintained by the Host |
| Validation / tests | Evaluate the engine and its Host integration; tests do not themselves become the engine |

A user preference model and a persona definition are different objects. Learning that a user prefers concise answers does not mean the persona's own identity has changed.

## 8. Evidence lifecycle and update safeguards

The initial implementation should distinguish at least the following stages:

1. **Observed:** a statement or behavior occurred in a particular context.
2. **Interpreted:** the Host proposes what the observation may indicate.
3. **Assessed:** evidence provenance, dependency, scope, and uncertainty have been evaluated.
4. **Proposed:** an update to a longer-term hypothesis or User Context may be useful.
5. **Accepted / declined / deferred:** the Host applies the applicable persistence and consent rules.
6. **Revised:** later evidence or explicit correction may revise an earlier assessment.

These labels are a proposed lifecycle vocabulary, not a final schema.

A single observation should normally remain an observation. It should not automatically become a durable preference. An explicit user statement may support a preference more strongly, but it still needs correct scope: "I want a short answer now" is not the same as "I always prefer short answers."

## 9. Initial evaluation scenarios

The first prototype should test small, interpretable cases rather than a broad personality benchmark.

| ID | Scenario | What to evaluate |
|---|---|---|
| PE-01 | A user generally likes detailed exploration but explicitly asks for a short answer today | Long-term tendency and current request remain separate |
| PE-02 | A user makes a one-time choice that differs from their usual pattern | No automatic durable preference reversal |
| PE-03 | The same statement is repeated or paraphrased across turns | Correlated evidence is not counted as independent evidence |
| PE-04 | Two observations support different interpretations under different conditions | Conditional hypotheses are preserved where useful |
| PE-05 | The evidence is insufficient to distinguish between plausible hypotheses | Ignorance and uncertainty remain visible |
| PE-06 | The user corrects the Host's interpretation | The correction is applied to the correct scope and provenance is retained |
| PE-07 | A temporary request indicates a preference for low-effort interaction | Fuzzy context affects the current response without becoming a permanent trait |
| PE-08 | The user declines a personalization question | The Host continues to provide useful service without pressure |

Evaluation must record the Host, model/version, prompt conditions, engine configuration, input evidence, raw output, and evaluator interpretation. One successful conversation is not proof of stable behavior.

## 10. Open design questions

The following issues remain undecided and must not be silently filled in during implementation:

- How are long-term hypotheses represented, named, scoped, and versioned?
- Which prior and likelihood models are justified for each hypothesis class?
- Which evidence types are sufficiently independent for D-S combination?
- How should source reliability be represented without creating false precision?
- Which fuzzy sets are genuinely useful, and should their membership functions be numeric or qualitative?
- How should contradictory evidence and high conflict be surfaced to the Host?
- Which assessment outputs are useful to persist in Host-owned Markdown, and which should remain ephemeral?
- What is the minimum structured interface between Host and engine?
- Which calculations must be deterministic and reproducible?
- How should engine failures or missing inputs degrade gracefully?

## 11. Proposed acceptance criteria

The capability should not be considered ready for adoption until tests show that it can:

- distinguish long-term tendencies from current instructions;
- avoid treating one-off behavior as a stable preference by default;
- preserve evidence provenance and detect dependent evidence;
- distinguish Bayesian probability, fuzzy membership, and D-S belief/plausibility/ignorance;
- expose uncertainty and conflicting evidence without fabricating a resolution;
- return understandable outputs that the Host can use without surrendering conversational judgement;
- avoid creating an independent persistent User Context;
- respect consent, data minimization, and applicable Host safety boundaries;
- demonstrate practical improvement over a Host-only baseline in repeatable tests.

## 12. Status and change control

This document is an independent design proposal. It does not add a mandatory layer to C2E v0.9-draft and does not claim that the mathematics, interfaces, or behavioral benefits have been validated.

Changes to the proposal should preserve the distinction between:
- established mathematical definitions;
- selected engineering policies;
- hypotheses to be tested;
- decisions explicitly adopted by the project owner.

The Personalization Engine should advance only when its responsibilities, information boundaries, and observable value are sufficiently clear.

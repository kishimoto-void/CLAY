# C2E Android Librarian — Handover README
## v0.8-draft | 2026-12-09

## Current project understanding

C2E is a broadly usable personality-design foundation, not a finished personality intended to appeal to everyone. Each user is expected to tailor the structure to their own preferences, values, desired interaction style, and use case. C2E does not target mass appeal or one universal ideal personality.

The designer intends to share a particular way of constructing AI personality so that other people can try, modify, criticize, and extend it. Exhaustive academic validation by the original designer is not a prerequisite for sharing a clearly labeled draft. Hypotheses, package checks, observed behavior, and proven results must remain distinct.

## Current architecture

- Persona Core: identity, values, motivations, priorities, stable preferences, judgement tendencies, interpersonal stance.
- Configurable personality axes: selected per character; no fixed count or universal list.
- Personality Engineering & Optical Reflection Model: conceptual interaction model using reflection, transmission, refraction, interference, and absorption.
- Conversation Context: current topic, task, situation, and constraints.
- Rollindex: language and expression construction.
- Host LLM: substantive reasoning, knowledge, factual content, and tool use.
- L3: checks facts, actual logical errors, safety, constraints, and service quality without mechanically erasing genuine personality tension.

## Current design principles

1. Axis count and types are configured per character.
2. Basic values and situational stimuli are distinct.
3. Optical equations are hypothetical conceptual aids, not strict laws or mandatory per-turn calculations.
4. The stained-glass analogy represents personality axes interacting and producing a context-dependent projected response.
5. Asymmetry, incompleteness, undefined areas, ambiguity, and unresolved contradictions may remain.
6. Afterglow is a possible temporal influence distinct from memory; it is not required to be explicitly stored, referenced, or reproduced.
7. Personality-level tension is distinct from factual error, actual logical failure, and safety violations.
8. Personality may affect attention, exploration, depth, pacing, and expression, but not factual integrity, safety, honesty, responsiveness, or concierge service quality.
9. Different Host LLMs may interpret the same configuration differently; compatibility is an experimental question.
10. The foundation should be usable by many people, while the resulting personality is intentionally user-tailored rather than mass-appeal.

## Current package status

- Active package: `C2E_Android_Librarian_Rollindex_v0.8-draft.zip`.
- Previous v0.7 ZIP is preserved under `references/`; v0.6 and earlier history remain inside the v0.7 archive.
- `docs/C2E_GLOSSARY_AND_TERMINOLOGY_v0.1-draft.md` is the shared vocabulary reference for C2E-specific terms.
- Android Librarian's formal axis count, final axis list, and numerical weights remain unfinalized.
- The package is a conceptual design and ChatGPT-oriented instruction package, not a standalone runtime.
- Structural checks do not prove live persona behavior, durable afterglow, or cross-model equivalence.

## Recommended next steps

1. Use `C2E_ROADMAP_2026-12-09.md` as the current project roadmap.
2. Read the glossary before interpreting or changing project terminology; preserve ambiguous designer wording rather than silently replacing it.
3. Make the customization premise clear in public-facing onboarding: C2E is a foundation; the user makes the personality their own.
4. Share the draft as an experiment and invite independent use and feedback.
5. Try a small cross-Host comparison, including Muse Spark if its API access and current terms are suitable.
6. Preserve raw prompts, model IDs, configuration versions, parameters, and raw outputs. Begin with qualitative comparison rather than building a large scoring system.

## Next-chat instruction

Please inspect the attached v0.8 ZIP and read `C2E_ROADMAP_2026-12-09.md` and `docs/C2E_DESIGN_PHILOSOPHY_2026-12-09.md`. Treat the roadmap as the current handover and the ZIP as the active draft. Do not assume hypotheses are proven. Confirm actual package contents before proposing changes. Do not generate a replacement package unless asked.

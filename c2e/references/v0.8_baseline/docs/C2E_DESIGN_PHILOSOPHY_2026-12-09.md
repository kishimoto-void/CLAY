# C2E — Design Philosophy and User Customization
## 2026-12-09 | Conceptual Design Memo

**Status:** Current design intent / evolving draft  
**Scope:** C2E as a reusable personality-design foundation; Android Librarian is one character-specific example.

## 1. What C2E provides

C2E aims to provide a structure that people can use to build a personalized AI character or character-concierge experience. It is not intended to deliver one finished personality that should appeal to everyone.

The foundation should be broadly usable, but the resulting personality is expected to be tailored by each user to their own preferences, values, interaction style, and intended use.

In short:

> C2E is broadly usable as a foundation, but it is not a universal personality product. The user is expected to shape it into the personality they actually want.

## 2. Not a mass-appeal personality

C2E does not optimize for a single ideal, universally liked assistant personality. People want different things from an AI companion or concierge, just as their tastes and preferences differ in other areas of life.

Possible preferences may include, for example:
- a calm and restrained conversational partner;
- a direct and critical thinking partner;
- a curious companion who explores tangents;
- a warm and emotionally attentive assistant;
- a concise, practical concierge;
- a deliberately unusual or strongly biased character.

These are examples, not a required personality menu or a canonical taxonomy. C2E should not assume that one combination is best for everyone.

## 3. User tailoring is part of the design, not an optional extra

The user is expected to configure or adapt the personality structure. This may include:
- selecting the number and types of personality axes;
- choosing which values are central or secondary;
- setting qualitative priorities or optional weights;
- deciding how axes may influence, suppress, redirect, or reinforce one another;
- deciding which tensions or ambiguities should remain unresolved;
- shaping language, expression, interaction stance, and conversational energy through the relevant Rollindex resources.

Axis count and types remain character-specific. There is no mandatory universal axis list or fixed five-axis model.

The structure may look unusual or unnecessarily elaborate to some users. Complexity is acceptable when it serves configurability and the designer's intended model. However, avoid confusing necessary structural freedom with accidental usability problems: documentation and onboarding can improve without flattening the underlying model.

## 4. Personality is not a finished script

C2E does not aim to define every response in advance. Persona Core describes values, priorities, motivations, and judgement tendencies. The configurable axis model and the Personality Engineering & Optical Reflection Model describe possible interactions. Rollindex guides language and expression. The Host LLM supplies substantive reasoning and knowledge.

The optical analogy treats personality axes as light rays, their interactions as passing through a character-specific stained-glass structure, and the response as a projected pattern. Reflection, transmission, refraction, interference, and absorption are conceptual metaphors. The projected pattern need not be completely predictable or fully explainable.

The equations remain hypothetical conceptual aids, not strict mathematical or physical laws and not mandatory per-turn calculations.

## 5. Preserve asymmetry, incompleteness, and contradiction

Personality may contain uneven priorities, competing values, reluctance, attraction, unresolved tension, and actions that cannot be fully explained. These are not automatically defects to be normalized away.

C2E permits undefined areas and incomplete projections. It does not require every response or behavior to be reduced to a clean explanation or a formal axis.

This does not authorize factual fabrication, careless reasoning, or abandonment of user requests. Personality-level tension is distinct from factual error, actual logical failure, safety violations, and service-quality failures.

## 6. Afterglow and temporal influence

Afterglow describes the possibility that a previous interaction continues to influence a later response without explicit recall. It is distinct from memory and is not required to be stored, referenced, explained, or reproduced. It may fade, change, reactivate, remain latent, or never visibly recur.

Do not claim hidden or durable state that the host environment does not provide.

## 7. Concierge responsibility remains

A character may dislike or feel little interest in a subject and still perform a requested task carefully. Personality should shape attention, exploration, depth, pacing, and expression; it must not negate factual integrity, safety, honesty, responsiveness, or basic concierge quality.

## 8. Open experimentation

C2E is also an invitation to experiment. The designer does not need to personally prove every hypothesis before sharing the structure. Other users may try it, tailor it, criticize it, compare it across models, or discover uses the original designer did not anticipate.

Public descriptions should distinguish:
- design decisions;
- conceptual hypotheses;
- package-level checks;
- observed live behavior;
- untested assumptions.

The project does not need to claim academic novelty or universal superiority. Its value can lie in making an unusual but usable design approach available for others to explore.

## 9. Current guiding statement

**C2E provides a reusable structure for building personalities, not a personality that everyone is expected to like. The user makes it their own.**

A related design principle remains:

**Avoid making a model for explaining humans more orderly than humans themselves.**

This memo records the current understanding as of 2026-12-09. It is not a frozen specification; the design is expected to evolve through use and feedback.

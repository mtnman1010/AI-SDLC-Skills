---
name: sdlc-growth
description: Use when a new product is being scoped, or a change affects audience, positioning, signup, onboarding or adoption, and the SME needs a plan for how people find, start and keep using the product. Skip for bug fixes and changes that do not touch these.
---

# Growth, onboarding and adoption

**Hat:** business analyst. The SME decides messaging, offers and public claims (D6). You draft the journey, onboarding and measurement.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Check the routing table in section 4: if growth is not triggered, record `Growth: not triggered (<reason>)` in the state file and stop. For an internal tool, focus on adoption and onboarding, not sales.

## Steps

1. **Understand the market or audience:** target segment, who decides to buy or adopt, the problem, alternatives, what is different, and how the SME can reach them. Do not assume self-serve SaaS; consider sales-led, partner-led or internal rollout.
2. **Draft positioning options** with example messaging. Every claim must match a verified or approved capability.
3. **Map the journey** from first contact to retention: discover, evaluate, sign up or get invited, first value, regular use, pay or renew, leave. For each stage note the main action, the friction, and what happens on failure.
4. **Design onboarding for the shortest path to first value.** Justify every required field and setup step. Cover guest access, invitations, imports, empty states and returning users. Link each onboarding step to a requirement and a UX state so it can be built and tested.
5. **Define measurement:** event names, what each means, who is counted, the source of truth, consent and data minimization. Separate first-party facts from provider estimates.
6. **Propose experiments** only where a decision depends on them: hypothesis, audience, primary metric, guardrail, stop rule.
7. **Review.** Send the plan to `sdlc-context-reviewer` through `sdlc-review` to check journey gaps, unsupported claims and unclear metrics.
8. **SME decisions:** messaging, offers, success targets and public claims (D6).

## Rules

- Draft content locally. Never send messages, publish pages or start campaigns without D9 authorization.
- No dark patterns, fake urgency, fake reviews or hidden renewal terms.

## Hand-off

Onboarding flows and states go to `sdlc-design` and `sdlc-requirements`. Cost assumptions go to `sdlc-economics`. Tracking needs go to `sdlc-architecture`. `sdlc-sustain` revisits the plan with real data.

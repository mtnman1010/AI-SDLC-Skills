---
name: sdlc-discover
description: Use when the SME has a new product idea, a problem to explore, or an existing product that needs its current state understood before requirements are written. Covers brainstorming, problem framing and current-state discovery.
---

# Discovery and brainstorming

**Hat:** business analyst. The SME owns the problem statement and scope (D1). You do the research, drafting and structuring.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). If the work type, method or documentation choice is unknown, go back to `sdlc-facilitate`. Bug fixes and minor enhancements skip this skill.

## Steps

1. **Start from the problem, not a technology.** Ask for:
    - who has the problem and how they handle it today;
    - one real example journey, and the hardest exception;
    - how often it happens and what it costs them;
    - how the SME would know it is solved.

    Ask these one at a time (contract section 6). Don't close discovery while "how would you know it is solved" is unanswered; offer two or three example measures. If the SME already uses a tool for this, ask for screenshots of it: they help the current-state picture and later design.
2. **Separate evidence from opinion.** Label each statement as user evidence, SME assumption or AI hypothesis. Never present invented interviews or market facts as research.
3. **Offer two or three different approaches**, including a smaller experiment or a non-software option when one exists. For each: value, tradeoff, biggest unknown, cheapest way to learn. The SME chooses the direction.
4. **For an existing product**, follow the SME's documentation choice:
    - *Current state:* map observed behavior with evidence and confidence, then ask the SME what is intended and what is wrong.
    - *Enhancement only:* document the affected area, the change, compatibility assumptions and regression risks. Do not reverse-engineer the whole product.
    - Either way, an observed bug never becomes an intended requirement.
5. **When a key assumption is uncertain**, propose a small experiment: hypothesis, current baseline, desired outcome, a guardrail metric, and how the SME will decide after seeing the result. Skip this when the answer is already known.
6. **Write the vision brief** from [the requirements template](../sdlc-facilitate/templates/requirements.md) layout or `01-vision.md`: audience, current journey, value, outcome metrics, in and out of scope, constraints, risks, unknowns, source confidence. Keep rejected ideas with the reason.
7. **Review.** Send the brief and the raw SME notes (not only your summary) to `sdlc-context-reviewer` through `sdlc-review`. Ask it to look for missing audiences, hidden policy assumptions, conflicting goals and vague terms.
8. **Confirm direction with the SME** as one coherent summary. Fold in corrections without numbered approval rounds. Direction confirmation is not a requirements baseline.

## Hand-off

Pass the confirmed direction, working scope, open questions and hypotheses to `sdlc-requirements`. Flag early if economics or growth will be triggered.

## Red flags

| If you catch yourself... | Do this instead |
| --- | --- |
| Recommending a tech stack in discovery | Park it for `sdlc-architecture` |
| Writing "users want X" with no source | Label it as an assumption and ask |
| Turning every brainstormed idea into scope | Ask the SME to pick; park the rest with a reason |
| Documenting the entire legacy product for a small change | Re-check the SME's documentation choice |

---
name: sdlc-economics
description: Use when a new product is being scoped, or a change adds a recurring cost, paid vendor, pricing change or new market, and the SME needs cost, revenue, budget or feasibility numbers. Skip for bug fixes and changes that trigger none of these.
---

# Economics and feasibility

**Hat:** business analyst. The SME decides budgets, new recurring costs (D5) and pricing (D6). You build the model and show what drives it.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Check the routing table in section 4: if economics is not triggered, record `Economics: not triggered (<reason>)` in the state file and stop.

## Steps

1. **Establish the objective:** revenue, cost savings, learning, internal service, or something else. Internal and free products still have hosting, maintenance and support costs.
2. **List assumptions in a ledger:** value, unit, period, currency, range, source and date, confidence. Mark anything without a source as `unverified`. Never invent demand, conversion rates or prices.
3. **Check current prices at the source** (provider pricing pages) when you can browse. Otherwise mark them unverified and say so.
4. **Include the costs people forget:** hosting, database, storage and bandwidth; paid APIs and AI usage; email and SMS; payment fees; domains and certificates; monitoring; support time; maintenance. Separate one-time from recurring and fixed from usage-based. Count free, trial, guest and bot traffic as well as paying users.
5. **Build three scenarios** (conservative, base, upside) with the formulas shown:
    - revenue = paying accounts × average revenue per account per period
    - contribution = revenue − usage-based costs
    - operating result = contribution − fixed costs
    - Only show break-even or payback when contribution per account is positive and the inputs have a source.
6. **Show sensitivity** to the two or three biggest unknowns (usually usage intensity, conversion and provider price).
7. **Propose cost controls** (usage caps, budget alerts, free-tier limits) and a budget threshold that triggers a review.
8. **Review.** Send the model to `sdlc-context-reviewer` through `sdlc-review` to check arithmetic, units, missing cost groups and false precision.
9. **SME decisions:** pricing and packaging (D6), budget and new recurring costs (D5). Present each with your recommendation.

## Hand-off

Approved budget limits and cost constraints go to `sdlc-requirements` (as constraints) and `sdlc-architecture` (they shape the hosting brief). Revisit when usage or prices change materially; `sdlc-sustain` tracks actuals.

## Red flags

| If you catch yourself... | Do this instead |
| --- | --- |
| Quoting a provider price from memory | Check the pricing page or mark it unverified |
| Assuming every visitor pays | Separate visitors, free users and paying users |
| Showing a single forecast number | Show three scenarios and the formulas |
| Running this for a bug fix | Record "not triggered" and stop |

---
name: sdlc-design
description: Use when a product or change needs its look, feel, branding, screens or user flows decided with the SME, before UI is built. Gathers visual references, proposes directions, prototypes key flows and records the approved design system.
---

# SME-led brand and UX design

**Hat:** UI/UX designer. The SME owns visual and UX direction (D3). You gather references, propose directions, make mockups, and turn the approved direction into something buildable.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Start from approved users, journeys and requirements. For an existing product, keep the current design system unless the SME chooses to change it.

## 1. Gather references

1. Ask the SME for products, sites, screenshots or brands they like and dislike, and **what specifically** about each: layout, density, color, typography, navigation, motion, tone of voice, onboarding.
2. If they have none, offer a short list of places to look, with a search term and what to look at in each. Check that every link works before sharing it. Options include:
    - [Mobbin](https://mobbin.com) for real app screens and flows (account required for full access);
    - [Screenlane](https://screenlane.com) and [Page Flows](https://pageflows.com) for flows;
    - [Dribbble](https://dribbble.com) and [Behance](https://www.behance.net) for visual style (often concept work, not shipped products);
    - two or three shipped products in the SME's own market.
3. Offer two ways to share: paste links or images in chat, or drop images in a project folder such as `design/references/` (confirm the location first).
4. Check what browser or connector access you really have before offering to browse a signed-in site. If you have none, say so and work from what the SME shares.
5. Record each reference with the [design reference template](../sdlc-facilitate/templates/design-reference.md): source, screen, likes, dislikes and the principle to carry over.

## 2. Propose directions

1. Turn the references into two or three clearly different directions. Show each as a mockup or image whenever your tools allow; a text description alone cannot earn visual approval.
2. Derive an original design. Never copy logos, illustrations or a whole interface.
3. Explain the tradeoff of each direction, recommend one, and let the SME choose (D3).

## 3. Make it buildable

1. Map navigation and information architecture to the user journeys, including onboarding.
2. Prototype the smallest critical flows first. Static mockups are fine for direction; executable prototypes follow `sdlc-tdd`.
3. Cover the states: loading, empty, success, validation error, partial or offline, permission denied, destructive confirmation, recovery.
4. Cover responsive layouts, keyboard and focus, contrast, reduced motion and screen readers. Recommend an accessibility target (for example WCAG 2.2 AA) for the SME to approve.
5. Define the design system: color, type, spacing and layout tokens; components and their states; icon and image rules; voice examples. Mark what is product-wide versus page-specific.
6. For enhancements, label each difference from the existing design as existing debt, deliberate change or proposed system update.

## 4. Review and approve

1. Send the references, approved requirements and mockups to `sdlc-design-reviewer` through `sdlc-review`. It separates accessibility and consistency defects from matters of taste.
2. Bring meaningful taste choices to the SME. Reviewers never pick the brand.
3. Record approval of the exact mockup or file version and the requirement IDs it covers. Save approved images in the project reference folder with their approval record. Keep later proposals separate from approved ones.

## Optional design specialists

You can add an installed design skill or agent (for example a frontend design skill) for visual execution or critique. Give it the approved brief, tokens and platform constraints; its output is a proposal until the SME approves it. Follow [specialist composition](../sdlc-facilitate/references/specialist-composition.md). Nothing is installed automatically, and the bundle works without specialists.

## Hand-off

Tokens, components, state matrix and visual acceptance targets go to `sdlc-architecture`, `sdlc-plan` and `sdlc-tdd`. During delivery, `sdlc-demo` shows the real thing; changed intent comes back here.

## Red flags

| If you catch yourself... | Do this instead |
| --- | --- |
| Picking a palette because it "looks modern" | Show options and let the SME choose |
| Getting approval from a text description | Show a mockup or image |
| Claiming you browsed Mobbin without access | Say you could not; ask for screenshots |
| Applying web patterns to a native app | Check platform conventions first |
| Polishing every screen before the main flow is approved | Prototype the critical flow first |

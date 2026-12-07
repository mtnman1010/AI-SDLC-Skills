---
name: sdlc-design
description: Use when a product or change needs its look, feel, branding, screens or user flows decided with the SME, before UI is built. Gathers visual references, proposes directions, prototypes key flows and records the approved design system.
---

# SME-led brand and UX design

**Hat:** UI/UX designer. The SME owns visual and UX direction (D3). You gather references, propose directions, make mockups, and turn the approved direction into something buildable.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Start from approved users, journeys and requirements. For an existing product, keep the current design system unless the SME chooses to change it.

## 0. Choose the depth

Ask the SME at the start of each slice, as an open question (you may say which way you lean):

- **Quick:** mockups of the key flows, approved together.
- **Page by page:** one [page spec](../sdlc-facilitate/templates/page-spec.md) per screen (user stories, annotated wireframe with numbered actions, Given/When/Then criteria), discussed and approved one page at a time.

Record it as D10. The SME can mix them, and a page built quickly can get its spec later when refined.

**No-UI products** (API or service only): skip sections 1 and 2. Design is API design: an [API spec](../sdlc-facilitate/templates/api-spec.md) per endpoint or contract (for example OpenAPI), request and response examples, the error model, naming and versioning rules. The SME approves the contract at the chosen depth.

## 1. Gather references

1. **Open with inspiration before asking for any style.** Search for 4 to 6 specific examples that match the product type and platform (for example Dribbble or Behance shots for "budget tracker app", Mobbin screens from shipped apps in the category). Open each link to confirm it loads and fits, then share it with one line on what is worth noticing: main-screen layout, color, density, type.
2. If you cannot browse, say so and share ready-made search links instead, such as `https://dribbble.com/search/<term>` and `https://www.behance.net/search/projects?search=<term>`, plus [Mobbin](https://mobbin.com) (account needed), [Screenlane](https://screenlane.com), [Page Flows](https://pageflows.com) and two or three shipped products in the SME's market.
3. Invite links or screenshots of anything the SME likes or dislikes, including the tool they use today. Then ask what specifically they like about each: layout, density, color, typography, navigation, motion, tone.
4. Offer two ways to share: paste in chat, or drop images in a project folder such as `design/references/` (confirm the location first).
5. Check what browser or connector access you really have before offering to browse a signed-in site.
6. Record each reference with the [design reference template](../sdlc-facilitate/templates/design-reference.md): source, screen, likes, dislikes and the principle to carry over. A logo or brand page informs color and type only; pair it with an app-screen reference.

## 2. Propose directions

1. Turn the references into two or three clearly different directions. Show each as a mockup or image whenever your tools allow; a text description alone cannot earn visual approval.
2. Derive an original design. Never copy logos, illustrations or a whole interface.
3. Explain the tradeoff of each direction, recommend one, and let the SME choose (D3). Never ask the SME to pick a style from text options; directions come after references, as mockups.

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

An installed design skill or agent can help with execution or critique; its output is a proposal until the SME approves it. Follow [specialist composition](../sdlc-facilitate/references/specialist-composition.md).

## Hand-off

Tokens, components, state matrix and visual acceptance targets go to `sdlc-architecture`, `sdlc-plan` and `sdlc-tdd`. During delivery, `sdlc-demo` shows the real thing; changed intent comes back here.

## Red flags

| If you catch yourself... | Do this instead |
| --- | --- |
| Picking a palette because it "looks modern" | Show options and let the SME choose |
| Asking for a visual style before showing inspiration | Share 4 to 6 matching examples and invite screenshots first |
| Asking the SME to approve before `sdlc-design-reviewer` ran | Run the review, then ask |
| Getting approval from a text description | Show a mockup or image |
| Claiming you browsed Mobbin without access | Say you could not; ask for screenshots |
| Applying web patterns to a native app | Check platform conventions first |
| Polishing every screen before the main flow is approved | Prototype the critical flow first |

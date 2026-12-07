# Intake guide

Read this when starting a new engagement. It expands step 3 of `sdlc-facilitate`. Question rules are in [the operating contract](operating-contract.md), section 6.

## The opening turn

Open with one line confirming the goal in the SME's own words, then ask question 1 alone, with your recommendation. Don't restate the request, list the phase roadmap or announce skipped phases in the first turn. Show the phase plan once, in the intake summary.

Example: "A private, login-protected budget tracker that runs on your computer. First question: Agile (build and demo small pieces, recommended) or Waterfall (spec everything first)?"

## The questions, in order

Ask one at a time, skipping anything the SME already said. Never ask an answered question again.

1. New product or change to an existing one? For an existing product: document the current state first, or only the change?
2. Agile or Waterfall? Two sentences each, recommend one, let the SME choose. Never choose silently. Agile here means demoable slices, not time-boxed sprints.
3. Execution mode: *Planning only* (real documents, no code) or *Implementation* (documents, then build). Offer *Dry run* only for a rehearsal (see contract section 8).
4. The outcome for the first version, as a pick list of likely features.
5. One combined question with defaults the SME can accept with "yes": users, deadline or budget, demo cadence, where documents live, and whether local commits after each task are allowed.

Never ask about the tech stack at intake; it is delegated to `sdlc-architecture`. Record what the SME said about hosting or data as constraints.

## The intake summary

One short message: work type, UI or no-UI, method, mode, outcome, constraints, the phases that will run and the ones skipped, the decision split (step 4), real capabilities (step 5) and where documents live. Then route to the first phase without asking "ready to proceed?".

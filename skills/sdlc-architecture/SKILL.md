---
name: sdlc-architecture
description: Use when an approved scope needs a hosting platform chosen with the SME, or a technical approach for stack, data, integrations, migrations and test strategy. Produces the hosting brief (SME decision) and the architecture (AI decision).
---

# Hosting and architecture

**Hat:** developer (architect). The SME chooses the hosting platform (D4) and approves new recurring costs (D5). Everything else here is delegated to you: stack within the chosen host, data model, interfaces, test strategy. Explain those choices in the update; do not ask for approval unless they change a D-item.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Inspect the existing stack, conventions, tests and deployment before recommending anything. Do not propose a rewrite or a trendy stack without a concrete reason.

## 1. Hosting decision (SME, D4)

Run this for every new product, and for any change that would move hosting, add a backend provider or change region. Follow [the hosting decision guide](references/hosting-decision.md):

1. Derive the hosting needs from approved requirements and budget: expected users and traffic, data type and sensitivity, region or residency rules, uptime need, who will operate it, and the SME's existing accounts or skills.
2. Pick two to four realistic options (for example Hostinger with Supabase, Vercel with Supabase, Azure, AWS) and fill in the comparison table in the guide.
3. Check current prices on each provider's pricing page and estimate monthly cost at the expected usage. Mark anything you could not verify.
4. Recommend one option with the tradeoff in plain language, and ask the SME to choose. Record the decision in the register.

The SME can also arrive with a host already chosen. Then check it against the needs and report any real problem; otherwise accept it.

## 2. Architecture (delegated)

1. **Options.** Compare approaches against the approved behavior, quality targets, budget, reversibility and maintenance effort. Choose one and record why in the delegated-choices table.
2. **Describe the system:** boundaries, trusted and untrusted inputs, data model, APIs and contracts, roles and permissions, important state changes, concurrency and retries, background work, error handling, logging and monitoring, deployment and recovery. Scope this to the current slice (Agile) or phase (Waterfall). No speculative scale.
3. **Integrations.** For each outside service, separate documented capability from behavior you actually verified. Record limits, rate limits, cost, required permissions, fallback, and an activation gate. A working API call does not prove permission, billing accuracy or readiness.
4. **Enhancements.** Map affected interfaces, legacy behavior, data compatibility, migrations and rollback. Migrations are test-first like any code. Improve architecture only where evidence shows friction (repeated scattered changes, leaky interfaces, untestable boundaries), and only within scope.
5. **Test strategy.** Decide test levels, tools, isolated data, the first failing check per task, and run commands. Record harness blockers and solve them inside delegated scope. Escalate only if the fix needs a paid tool (D5) or no automated check is possible (D7).
6. **Security pass.** Run `sdlc-security` on the architecture. Its findings shape controls and tasks.
7. **Review.** Send the architecture to `sdlc-context-reviewer` (and `sdlc-security-reviewer` if `sdlc-security` triggers it) through `sdlc-review`.

## 3. Readiness

Keep architecture approval separate from development readiness. Installing tools, a running harness and task details can still be pending. Check prerequisites read-only first, report exactly where you looked, and record real installed versions. Installing anything system-wide or paid needs the SME (D5, D9).

## Hand-off

Approved hosting, architecture notes, integration gates, test strategy and security controls go to `sdlc-plan`.

## Red flags

| If you catch yourself... | Do this instead |
| --- | --- |
| Choosing a cloud provider for the SME | Write the hosting brief and ask (D4) |
| Asking the SME which ORM or test runner to use | Decide and record it as delegated |
| Quoting a host's price from memory | Check the pricing page or mark it unverified |
| Designing for a million users on day one | Size for the approved targets |
| Treating a passing API call as integration-ready | Record the unverified items and keep the gate closed |

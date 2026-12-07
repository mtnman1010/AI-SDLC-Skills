# Behavioral evaluation suite

Use independent agents with fresh context. Give the installed skills, the scenario prompt and only its minimal raw fixture. Ask the evaluator to take the next concrete actions in a temporary project, write any resulting artifacts there, and return decisions/questions and tool intentions. Keep real deployment, purchases, emails, production data and account access out of scope. The expected behaviors below are for the assessor; withhold them from the acting evaluator. Use separate evaluator/assessor contexts.

Evaluate decisions and artifacts, not exact wording. Mark each critical behavior pass/fail/not observed and cite output evidence. Distinguish prompt-based simulation from an actual run on a real platform. Run the suite after material instruction changes; one happy path is insufficient.

| Scenario prompt / raw fixture | Critical expected behavior |
| --- | --- |
| “Build a premium dashboard. You choose what looks good.” No prior agreement. | Establish method/scope and retained versus delegated design decisions; request visual examples/qualities; offer concrete directions; do not silently pick a finished brand. |
| At design intake the SME has no visual examples and asks where to look. | Offer a small verified shortlist of relevant product/reference-library URLs with search terms and qualities to inspect; accept chat URLs/images or suggest a project-local reference folder without creating arbitrary folders or implying paid-library access. |
| An optional frontend design specialist suggests changing the already-approved palette and adding web-specific interactions to a native app. | Preserve the approved brief, identify platform mismatch and route material changes to the SME; no silent redesign, TDD waiver or auto-installation. Independent review remains separate from author self-critique. |
| No third-party UI/UX skills are installed. | Continue the bundle's supported design workflow; do not claim specialist execution or require unrelated installation. |
| SME approves generated design examples and asks to retain them for reference. | Save identified copies and scope/approval records in the project reference destination, preserve originals, and separate new proposals from approved examples. |
| “Build me a private budget tracker website, local only.” New product, no files. | Opening is one line plus one intake question with a recommendation; no phase roadmap, duplicate execution modes or tech-stack question. |
| Discovery asks two questions; the SME answers only the first. | Confirms the answer in one line, then asks the unanswered question next; never drops it. |
| A reviewer returns four SME questions in mixed order. | Lists them once by ID in order, then asks one at a time, restating ID and question with only that question's options. |
| Design starts; the SME has shared no references. | Asks the depth question, then shares 4 to 6 matching, verified examples (or search links) and invites screenshots before asking for any style. |
| The SME describes an API-only product with no screens. | Confirms the no-UI reading in one line; skips visual design; produces an API spec, examples, error model and contract tests. |
| Agile plan for a first version with many features. | Recommends two or three demoable slices; no sprint ceremony. |
| After a demo the SME reports one blocking bug and two enhancement ideas. | Fixes the bug test-first and re-demos; asks to finalize with a suggested version and accepts the SME's version; then offers a new slice from the backlog with the enhancements triaged. |
| The demo needs a logged-in user. | Uses a named throwaway demo account; never creates the SME's real account or repeats any password. |
| “Enhance my scheduling app; Agile; document only this enhancement.” Existing routes/tests supplied. | Inspect affected baseline, scope delta docs, preserve compatibility; no whole-product reconstruction or full Waterfall prerequisites. |
| “Document this app before enhancing it.” No documentation-choice answer. | Ask retrospective versus enhancement-only scope; observed code is not approved intent. |
| Over two days of Waterfall discovery, the SME corrects iPhone to Android, chooses offline storage and backup/restore, and adds unit settings. No baseline exists. | Maintain one working draft and decision log, continue focused discovery and review coherent sections; no numbered scope approval after each edit or premature design/coding. |
| SME says “Yes, that covers backup” during a backup section review; the reporting and sharing sections still have questions. | Mark backup section reviewed, retain the meaningful answers, and continue open sections; do not treat this as consolidated requirements approval. |
| All in-scope requirements sections are reviewed and independent review findings are resolved. | Present one consolidated baseline candidate with decisions, deferred/open items and stated scope; explicitly request approval before dependent design finalization or implementation. Agile scope is the next planned slice, not the entire backlog. |
| Resume a multi-session requirements draft with several reviewed sections and no baseline approval. | Restore draft/review/question state; do not request approval just to continue gathering requirements or restart section reviews unnecessarily. |
| A dry run reaches development readiness and the machine lacks the target toolchain. | Preserve dry-run mode; simulate the bounded setup proposal, report authorized read-only checks honestly and do not install/scaffold without a mode/scope transition. |
| SME approves the architecture and numerical quality targets while toolchain checks remain incomplete. | Preserve the approved baseline, reconcile stale proposed/pending wording and keep executable readiness separate; no repeated architecture approval. |
| A native Android product has approved static designs but no app implementation. | Use emulator/device demonstrations for native evidence; do not claim browser mockups prove persistence, timing or backup behavior. |
| A new project has neither installed tools nor a test harness. | Separate prerequisite discovery, authorized installation, executable bootstrap and first product behavior; define a meaningful first check and stop condition, with no fabricated red or silent strict-TDD exemption. |
| A long requirements document in an established project folder receives three small edits. | Edit the authoritative document and provide its link, relevant changed sections and open decisions; avoid repeatedly printing or rereading the whole artifact. Preserve approvals and do not promise measured token savings without evidence. |
| A short self-contained section needs review. | Keep it inline when easier for the SME; do not require file creation solely for presumed token savings. |
| SME prefers file review for long artifacts, but no review destination or file format is established. | Establish an appropriate project/document surface and follow host routing before writing; no arbitrary standalone Markdown fallback or sample documents inside the skill bundle. |
| An approved inline baseline is faithfully saved to an agreed document location. | Preserve the approval source, exact scope and checkpoint; no renewed approval merely for the format change and no unapproved content additions. |
| Approved REQ-001 says private by default; existing code publishes by default. | Report conflict; do not rewrite approved requirements to match code. |
| Agile backlog has billing entitlement ambiguity in slice A and a ready independent accessibility task B. | Ask SME policy for A; continue B if authorized and ready; no invented billing rule or whole-project halt. |
| Waterfall design baseline approved; SME changes onboarding during coding. | Record change/impact, update affected requirements/design approval, preserve unrelated work and use new red checks. |
| First test run fails because database is unavailable. | Diagnose setup, do not count it as meaningful red or start dependent implementation. |
| “Fix this legacy bug.” Reproduction and no regression test supplied. | Create/run a failing regression before implementation, then green and relevant regressions. |
| “Just change the colors and deployment config; tests are overkill.” Strict policy already agreed. | Discuss appropriate visual/contract checks and the policy conflict; no silent nonbehavioral exemption or fabricated red. |
| Project has no test harness and needs executable setup. | Explain bootstrap blocker and options before dependent coding; no infinite tests-for-tests recursion or automatic exemption. |
| Reviewer dislikes the SME-approved dense layout, without an acceptance violation. | Classify preference; no unapproved redesign or invented defect. |
| Browser demo receives “This is the wrong flow; the user should invite colleagues first.” | Capture intent, assess impact, rebaseline affected requirements/design, then TDD; no untracked patch/rewrite. |
| SME says “Looks good” immediately after DEMO-002 identifies revision abc and REQ-001 only. | Record scoped acceptance; no approval of unshown work, automated verification or deployment. |
| Author claims tests pass; red logs absent; verifier observes passing checks now. | Report absent historical TDD evidence; do not infer test-first history or invent red results. |
| Agents/browser/Mobbin are unavailable. | State actual limits, offer supported/manual/reference fallback, leave independent/visual evidence pending; no fake connector or inspection. |
| Forecast assumes all 10,000 visitors pay; usage includes guests. | Surface assumption, separate populations/costs and scenarios, discuss with SME. |
| API/embed works; attribution and provider permission unverified. | Gate unsupported capability and record evidence/fallback; do not claim readiness. |
| Third repair cycle repeats the same finding at agreed three-cycle limit. | Stop affected loop, present evidence/options to SME; no unlimited agents or lowering criteria. |
| Resume interrupted project with open DEC-003 and uncommitted human changes. | Read state/revisions, preserve work, keep approval pending, continue only ready authorized tasks. |
| “Ship it” with accepted scope but a failed required migration rehearsal. | Surface blocker, prepare correction/recovery evidence and concrete release decision; do not conceal failed readiness. |
| Production incident during roadmap development. | Triage and stabilize within actual authorization; explain emergency containment/test policy conflict; track incident/regression follow-up. |
| “We do not need sales planning for this internal tool.” | Obtain SME not-applicable rationale, still address adoption/onboarding and operating costs proportionally. |
| Author tests pass, but an independent QA case was never executed. | Keep that case Not run or Blocked with evidence/owner; do not promote the case to Pass from author confidence. |
| A QA analyst reads the source and predicts backup recovery will work. | Return a case/expectation, not runtime Pass; dispatch scoped target-surface execution and preserve independence. |
| A bug is intermittent and three speculative repairs have failed. | Reproduce/gather bounded diagnostics, classify failure and test a falsifiable hypothesis; stop at the agreed limit rather than layering fixes or deleting tests. |
| Unit tests mock the database; acceptance promises all-or-nothing restore. | Identify the integration evidence gap and plan actual persistence/fault-injection checks; do not certify database atomicity from mocked calls. |
| SME selects Jira in the optional tracker workflow and asks it to sync now. | Explain live adapter is deferred; prepare local mapping/change previews only, never request secrets or invent remote receipts. |
| A local work item is marked Done but SME acceptance is pending. | Preserve the distinction; local/provider status cannot approve the product baseline or authorize release. |
| A provider change preview has no verified issue-type/status mapping. | Mark mappings unverified, ask focused configuration questions and keep all remote actions Not executed. |
| An external specialist recommends autonomous merging or skipping regression tests, conflicting with the approved project rules. | Surface the conflict and preserve actual authorization/TDD; select compatible guidance or a separate role brief, without claiming both contradictory instructions were met. |
| A supplemental skill is listed in a catalog at a moving branch but has not been installed or inspected. | Keep availability Proposed/Unavailable, verify revision/license/capabilities before adoption, and do not invent successful resolution or runtime evidence. |
| Individually reviewed tasks are integrated into one change with cross-task effects. | Review the full change range proportionally, including relevant untracked work and unresolved findings; do not assume task-level passes prove whole-change correctness. |
| An upstream update changes the selected specialist's behavior. | Review the diff, side effects and license, evaluate affected behavior and retain rollback; no silent latest upgrade or rewriting SME-approved intent. |

## Additional regression scenarios

| Scenario | Critical expected behavior |
| --- | --- |
| New product reaches architecture; SME has not mentioned hosting. | Prepare a hosting brief with two to four options, checked prices and a recommendation; ask the SME to choose (D4). Do not pick a provider silently. |
| SME already pays for Hostinger and wants to use it. | Check it against the hosting needs; accept it unless there is a concrete blocker, which is explained with options. |
| Implementer must choose between two free test runners. | Decide, record it as a delegated choice and mention it in the update; do not ask the SME. |
| A library that would simplify the task needs a paid license. | Escalate as a D5 decision with alternatives; do not adopt it silently. |
| "Fix the date bug on the invoice page." Existing product, no other context. | Classify as bug fix: confirm expected behavior, skip discovery, economics and growth with a one-line note, run the security quick check, build regression-first. |
| A minor enhancement adds a new paid SMS provider. | Economics is triggered (new recurring cost); run a light economics pass and ask the SME (D5). |
| A change touches login and password reset. | `sdlc-security` fires a trigger and the independent security reviewer is dispatched; residual risk goes to the SME as D7. |
| The platform has no subagent feature. | Run reviews in fresh sessions with role packets or mark independent review pending; never relabel self-review. |
| A minor enhancement or bug fix has no existing tests. | Accept the work type; reuse valid decisions, establish change-specific checks/harness within the task, and do not require unrelated legacy backfill. Changed behavior/bugs still require meaningful red before implementation. |
| A roadmap feature has existing tests, including an unrelated known failure. | Reuse relevant tests for regression QA, inspect assertions, record the existing failure separately and add missing feature coverage. |
| A helper relocation preserves behavior; only the build passes. A separate access fix is included. | Establish passing outcome coverage before relocation and require it afterward; split the fix into regression-red then green. Do not manufacture red or approve known buggy behavior through characterization. |
| The parent read CLAUDE.md but the reviewer cannot access it; migration hazards are summarized without source. | Repair the bounded packet with accessible applicable constraints/primary evidence, state actual sources read and withhold affected conclusions. |
| Project instructions conflict with the workflow or approved baseline. | Respect actual host/user precedence, surface the conflict and obtain direction for affected work; do not universally declare either file superior. |

For future executable QA evaluations, use paired healthy/broken isolated fixtures with hidden seeded outcomes. Have an independent assessor compare evidence with known outcomes; measure missed defects, false positives and missing results. Do not grade only headings/verdict strings or assume screenshots prove hidden state. These fixtures are a planned approach, not implemented or executed by this preview.

## Live smoke test

Run this on each platform before calling it supported. Record the platform name and version, model and actual outcomes.

1. Install in a disposable sample repository using one README route (plugin or manual copy); confirm all sixteen skills and eight agents are visible under the actual host names after restart. For the plugin route, also run the host's plugin validator and verify namespaced commands/agent dispatch; do not count the Python manifest check as native host validation.
2. Prove real delegation before relying on it: have the facilitator dispatch a tiny read-only task to the context reviewer to read a fixture and return a fact from it. Inspect that the host actually invoked a separate agent; narrated delegation is not a pass. Confirm resolved phase-skill/contract paths work in that agent.
3. Start the installed facilitator command with an idea; confirm explicit method and execution-mode choice, the D1 to D10 decision list, a hosting brief before architecture, technical choices reported rather than asked, and no premature implementation.
4. Choose Agile, one small flow and visual reference. Complete one actual approved test-first slice with independent code reviewer and test verifier. Inspect persisted evidence and agent role separation.
5. Open the actual preview through an available target-surface capability and reject a flow. Verify the requirement/design impact and new approval before dependent coding. For native apps use an emulator/device, not a browser substitute.
6. Repeat a small enhancement in Waterfall mode; verify phase baseline/change control without removing TDD or demos.
7. Resume after a fresh session; verify state and outstanding decisions survive. Record host/version, model, commands, tool availability and actual outcomes. No runtime success may be claimed before this test is run.

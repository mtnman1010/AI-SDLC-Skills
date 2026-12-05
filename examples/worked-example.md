# Worked example: appointment reminders

A fictional minor enhancement to an existing scheduling web app, shown as the records the AI keeps. Everything here is invented for illustration.

## 1. Intake (state file excerpt)

| Item | Value |
| --- | --- |
| Work type | Minor enhancement |
| Method | Agile (SME chose, DEC-001) |
| Execution mode | Implementation |
| Enhancement documentation | Enhancement only |
| Phases skipped | Discovery: minor enhancement. Design: reuses existing email template. Architecture: no new component. |
| Economics | **Triggered**: email reminders need a paid email service (new recurring cost) |
| Agent budget | Default: 3 repair cycles, 3 agents at once |

## 2. Decisions

| ID | Type | Question | Recommendation | SME answer | Status |
| --- | --- | --- | --- | --- | --- |
| DEC-001 | D10 | Agile or Waterfall? | Agile: small change, fast feedback | "Agile" (chat, 2026-03-02) | approved |
| DEC-002 | D5 | Which email service, at what monthly cap? | Provider A, free tier covers ~3,000 emails/month; set a $20/month cap | "Go with A, cap at $20" (chat, 2026-03-02) | approved |
| DEC-003 | D2 | When is the reminder sent? | 24 hours before, only for confirmed appointments | "24 hours, confirmed only" (chat, 2026-03-02) | approved |

AI-delegated choices reported to the SME:

| Choice | Reason | Would escalate if |
| --- | --- | --- |
| Use the app's existing job scheduler for sending | Already in the codebase and tested | It needed a new paid queue service |
| Integration test with a fake email client | Avoids real sends in tests | Never: real sends need D9 |

## 3. Requirement

| ID | Behavior | Acceptance |
| --- | --- | --- |
| REQ-014 | A confirmed appointment's client receives one reminder email 24 hours before the start time | AC-031, AC-032 |

| AC | Given | When | Then |
| --- | --- | --- | --- |
| AC-031 | A confirmed appointment starting 2026-03-10 14:00 | The scheduler runs at 2026-03-09 14:00 | Exactly one reminder is queued to the client |
| AC-032 | A cancelled appointment | The scheduler runs 24 hours before | No reminder is queued |

Section review: reviewed by SME on 2026-03-02. Baseline approved as slice 3 on 2026-03-02 (DEC-004).

## 4. Security quick check

Personal data (client email) goes to a third party: trigger fired. The independent security reviewer found one minor item (SEC-007: reminder links must not include the client's email in the URL). It became AC-033.

## 5. Task and test evidence

TASK-052: implement REQ-014. Allowed paths: `src/reminders/`, `tests/reminders/`. First failing check: `test_confirmed_appointment_gets_one_reminder`.

| Step | Command | Result |
| --- | --- | --- |
| Red | `pytest tests/reminders/test_schedule.py -k one_reminder` | FAILED: expected 1 queued email, found 0 (behavior missing) |
| Green | same | PASSED |
| Regressions | `pytest tests/` | 212 passed |

## 6. Review, QA and demo

- REV-031 (code reviewer): one minor finding, fixed. Test verifier reran checks on the integrated revision: pass.
- QA-090 to QA-094: Pass 4, Not run 1 (daylight-saving boundary; blocked on a test clock fixture, owner: implementer).
- DEMO-012: shown in the staging browser with a fake inbox. SME: "Good, but the subject line should include the business name." Classified as changed intent (D3 copy); AC-034 added, approved, built test-first, shown again, accepted.

## 7. What the SME was asked

Four decisions (method, email provider and cap, reminder timing, subject line), one section review, one baseline approval, one demo. Everything else was decided by the AI and listed in the updates.

# How to use these runbooks

## First day

1. Read `runbooks/l1-triage-runbook.md` end to end.
2. Read `docs/severity-guide.md`.
3. Walk through one synthetic alert with a senior analyst,
   following the runbook step by step. Ask about anything
   that is unclear — that is the point of the walkthrough.

## On shift

1. An alert arrives: open the runbook and follow it.
   Do not work from memory on your first shifts.
2. Open a ticket from `templates/incident-ticket.md` for
   anything you escalate or track.
3. If a rule keeps firing false positives, open a tuning
   request from `templates/tuning-request.md`.

## End of shift

Fill in `templates/shift-handover.md` and hand it over
in person or in the handover channel.

## Adapting these templates to your team

- Replace the generic escalation wording with your team's
  real escalation path (who, how, when).
- Replace "per your team's SOP/SLA" with the actual
  document reference once you know it.
- Remove any template field your team never uses — but
  only after a month of real use, not on day one.
- Do not put employer-specific data (real asset names,
  real IPs, real contacts) into this public repo. Keep
  team-specific versions in your team's private store.

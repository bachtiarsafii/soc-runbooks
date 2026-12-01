# soc-runbooks

L1 SOC triage runbook, incident ticket and shift handover templates, severity guide, and tuning-request template.

Repo description: L1 SOC triage runbook, incident ticket and shift handover templates, severity guide, and tuning-request template.

GitHub topics: soc, runbook, incident-response, triage, templates

## Objective

Give a new L1 analyst one place to work from during a shift:
a triage runbook to follow for every alert, templates for the
ticket and the handover so nothing is forgotten, a severity guide
to make the call consistently, and a tuning-request template for
rules that keep firing false positives.

## Tools

- Markdown (no code, no dependencies)
- Python 3 (stdlib only) — only for `scripts/check_templates.py`,
  which checks the templates contain their required fields

## Architecture

```
Alert arrives
  |
  v
read -> add context -> enrich -> decide -> escalate
  |        |             |          |           |
  |        |             |          |           +--> templates/incident-ticket.md
  |        |             |          +--> docs/severity-guide.md
  |        |             +--> ioc-enricher / VirusTotal / AbuseIPDB
  |        +--> asset, owner, business impact
  +--> alert + raw log
  |
  +--> false positive? --> templates/tuning-request.md
  |
  +--> end of shift --> templates/shift-handover.md
```

The workflow is the same for every alert. The runbook
(`runbooks/l1-triage-runbook.md`) is the step-by-step version;
`docs/how-to-use.md` explains how a new L1 uses these files.

## How to run

There is nothing to install. Read the runbook, then copy the
templates when you need them:

```bash
# Check the templates are complete (stdlib only, no dependencies)
python3 scripts/check_templates.py

# Start a triage
# 1. Open runbooks/l1-triage-runbook.md and follow it step by step.
# 2. Open a ticket from templates/incident-ticket.md.
# 3. At shift end, fill in templates/shift-handover.md.
```

## How it was validated

`python3 scripts/check_templates.py` was run by the builder in
this environment: **40/40 checks passed, exit code 0**. It verified
every template contains its required headings/fields and a labelled
SYNTHETIC worked example. The worked examples (incident ticket,
shift handover, tuning request) use the same synthetic lab scenario
as `siem-detection-lab` — attacker 203.0.113.50, host lab-web —
and are not real incidents.

No live SOC run was performed. These runbooks have not been used
on a real incident in this environment; validate them with a
read-through and a tabletop exercise with your team before
relying on them.

## Limitations

- These are generic templates. They do not contain your team's
  real asset inventory, escalation contacts, or SLA numbers —
  those must be filled in per team (the templates say so where
  it matters).
- The severity guide uses generic definitions. Your team's
  SOP/SLA is authoritative; if it disagrees with this guide,
  follow your SOP/SLA.
- A runbook does not replace training. A new L1 should walk
  through it with a senior analyst at least once before using
  it alone on shift.

## What I would improve next

- Add a tabletop exercise: three synthetic alerts to triage
  against the runbook, with expected decisions. (The worked
  example ticket is done — see `templates/incident-ticket.md`.)
- Link each runbook step to the matching section of the severity
  guide, so the decision point is one click away.
- Review the templates after the first month of real use and
  remove any field nobody fills in.

## Lessons

- A template that asks for everything gets filled in with
  nothing. The ticket template asks for the fields L2 actually
  needs to start without re-investigating — and nothing else.
- Writing the severity definitions down before an incident
  happens is what makes the call consistent at 3 a.m.
- The handover template exists because the most common way an
  incident gets dropped is a shift change, not a missed alert.

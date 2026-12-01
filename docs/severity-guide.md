# Severity Guide

Use this guide to make the severity call in
`runbooks/l1-triage-runbook.md`. If your team's SOP/SLA
disagrees with this guide, follow your team's SOP/SLA — this
guide is generic.

## Critical

Active harm, or harm that is imminent and needs immediate action.

- Examples: ransomware encryption in progress, active data
  exfiltration, a compromised privileged account being used
  right now, a public-facing service taken over.
- Action: escalate to L2 immediately, then complete the ticket.
- Do not wait for a perfect ticket while a Critical incident
  is active.

## High

Real and needs action now, but not yet causing active harm.

- Examples: confirmed malware on a workstation, a successful
  login after a brute-force attack, a vulnerable public service
  being probed with follow-up activity.
- Action: escalate to L2 with a complete ticket, promptly.

## Medium

Real, but contained or low impact.

- Examples: a single blocked intrusion attempt with no
  follow-up, a low-privilege account anomaly with no lateral
  movement, a known-vulnerable asset with no exploitation seen.
- Action: ticket it, monitor, hand over if still open.

## Low

Minor, informational, or a single event with no impact.

- Examples: a single failed login, a blocked scan with no
  follow-up, a policy violation with no security impact.
- Action: ticket or close with a reason, per your team's practice.

## If you cannot decide

Escalate rather than closing. Say what evidence is missing.
A wrong escalation costs a conversation; a wrong close can
cost an incident.

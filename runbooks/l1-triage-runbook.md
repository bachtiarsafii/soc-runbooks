# L1 Triage Runbook

Follow these steps for every alert, in order. If you are unsure
at any step, ask a senior analyst — do not guess a severity.

## The workflow

```
read -> add context -> enrich -> decide -> escalate
```

## 1. Read

- [ ] Read the alert title, severity, and source.
- [ ] Read the raw log lines the alert is based on — not just the
      alert summary.
- [ ] Note the time the alert fired and the time of the earliest
      related log line.
- [ ] Check whether the same alert fired before (duplicate?).

## 2. Add context

- [ ] Which asset is this? (hostname, IP, owner, business impact)
- [ ] Is the asset in scope for monitoring, or is it a test/lab asset?
- [ ] Is there a change window, deployment, or known maintenance
      that explains this?
- [ ] Who owns the asset, and who should be told if it is real?

## 3. Enrich

- [ ] Enrich every IoC in the alert (IP, domain, URL, file hash)
      with VirusTotal and AbuseIPDB (see `ioc-enricher`).
- [ ] Record the enrichment result in the ticket — verdict and
      score, not just "checked".
- [ ] Correlate: check the same asset/IP in the SIEM for other
      alerts in the same time window.
- [ ] If the IoC is unknown to both sources, say so. Unknown is
      a result, not a failure.

## 4. Decide

Use `docs/severity-guide.md`. Decide one of:

| Decision | What it means | Next step |
|----------|---------------|-----------|
| False positive | Benign activity the rule misread | Close with reason; consider a tuning request |
| True positive, Low/Medium | Real, but contained or low impact | Ticket it, monitor, hand over if still open |
| True positive, High | Real and needs action now | Escalate to L2 with a complete ticket |
| True positive, Critical | Real, active harm or imminent harm | Escalate to L2 immediately, then ticket |

- [ ] Write the decision and the evidence for it in the ticket.
      "It looked bad" is not evidence. Quote the log line.
- [ ] If you cannot decide from the evidence available, escalate
      rather than closing. Say what is missing.

## 5. Escalate

- [ ] Open a ticket from `templates/incident-ticket.md` and fill
      in every field. L2 should be able to start without
      re-investigating.
- [ ] For Critical/High: escalate first, then finish the ticket
      if the situation allows. Do not wait for a perfect ticket
      while an incident is active.
- [ ] Note the escalation time and who accepted it.
- [ ] If the alert is a false positive caused by a rule, open a
      tuning request from `templates/tuning-request.md`.

## False-positive handling

- A single false positive: close with the reason, no tuning request.
- The same rule firing false positives repeatedly: open a tuning
  request. Attach the false-positive evidence (log lines, why they
  are benign). Do not edit the rule yourself without approval.

## End of shift

- Fill in `templates/shift-handover.md` before you leave.
- Every open incident must have an owner for the next shift.
- If you escalated something and it is still open, say so
  explicitly in the handover.

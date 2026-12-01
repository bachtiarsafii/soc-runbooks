# Shift Handover

> **SYNTHETIC SAMPLE — worked example.** Every value below comes
> from the lab scenario in `../siem-detection-lab` (attacker
> 203.0.113.50, host lab-web, 14 Sep 2026). It is not a real shift.
> Copy this file and replace the values with your real handover.

Fill this in at the end of every shift. Hand it to the incoming
analyst in person or in the handover channel — do not just leave
it in a file.

## Outgoing shift

SOC Analyst L1 (synthetic), 14 Sep 2026, 02:00–10:00 UTC.

## Incoming shift

Next L1 analyst (synthetic).

## Open incidents

- INC-2026-0914-01 — SSH brute force + successful root login on
  lab-web. Severity: High. Status: Escalated, owner is L2.
  See `templates/incident-ticket.md`. No other open incidents.

## Watch items

- 203.0.113.50 — source of the brute force on lab-web; watch for
  further login attempts or deny bursts from this IP.
- lab-web (192.0.2.10) — L2 is containing INC-2026-0914-01;
  expect the `backupsvc` account to be disabled and the host
  rebuilt or reimaged.
- Rule 100100 (SSH brute force) — fired 8 times in one chain
  this shift; note any further firing from new sources.

## Tuning requests

- TR-001 (rule 100104, FortiGate deny burst) — pending, see
  `templates/tuning-request.md`. No other tuning requests open.

## Handover checklist

- [x] Every open incident has a named owner for the next shift.
- [x] The incoming analyst has read this handover.
- [x] Any Critical/High incident still open was discussed verbally,
      not just written here.
- [x] The next shift knows where the tickets live.

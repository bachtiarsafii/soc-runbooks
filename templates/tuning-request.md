# Tuning Request

> **SYNTHETIC SAMPLE — worked example.** Every value below is
> from the lab scenario (approved scanner 198.51.100.23, rule
> 100104). It is not a real tuning request. Copy this file and
> replace the values with your real false-positive evidence.

Open this when a rule keeps firing false positives. Do not edit
a detection rule yourself without approval — propose the change
here and let the rule owner decide.

## Rule name

100104 — FortiGate deny burst (10 or more `action=deny` events
from one source in 60 seconds, level 10).

## False-positive evidence

Every Monday at 03:00 UTC the approved weekly vulnerability
scanner at 198.51.100.23 (RFC 5737 documentation IP, synthetic)
sweeps the lab network and produces 10+ deny events in under
60 seconds, which fires rule 100104. Example lines:

```
Sep 15 03:00:04 lab-web fortigate: date=2026-09-15 time=03:00:04 srcip=198.51.100.23 dstip=192.0.2.10 action=deny policyid=4 service=ssh
Sep 15 03:00:06 lab-web fortigate: date=2026-09-15 time=03:00:06 srcip=198.51.100.23 dstip=192.0.2.10 action=deny policyid=4 service=ssh
```

The scanner is on the approved list, the denies are expected
scan behaviour, and there is no follow-up activity from the
scanner outside the scheduled window. This is benign.

## Proposed change

Exclude 198.51.100.23 from rule 100104, or raise the threshold
to 20 denies in 60 seconds for that source only. Do not change
the rule for any other source.

## Risk

A real deny burst from a compromised scanner host would be
missed if the exclusion is applied. Compensating check: scanner
traffic is monitored separately, and any deny burst from a
non-scanner source still fires rule 100104 unchanged.

## Approval

Pending — rule owner (synthetic).

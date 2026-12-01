# Incident Ticket

> **SYNTHETIC SAMPLE — worked example.** Every value below comes
> from the lab scenario in `../siem-detection-lab` (attacker
> 203.0.113.50, host lab-web, 14 Sep 2026) and the enrichment table
> in `../ioc-enricher`. It is not a real incident. Copy this file
> and replace the values with your real incident data.

Copy this template for every incident you escalate or track.
Fill in every field — L2 should be able to start without
re-investigating.

## Title

SSH brute force followed by successful root login on lab-web (INC-2026-0914-01)

## Severity

High — per `docs/severity-guide.md`, "a successful login after a
brute-force attack" is a High example: real, needs action now, not
yet causing active harm.

## Time detected

2026-09-14 02:12:38 UTC — Wazuh rule 100100 fired after the 8th
failed login. First failed login: 02:11:07 UTC.

## Source

Wazuh rule 100100 (SSH brute force, T1110.001), level 10, on
lab-web; followed by rule 100101 (successful login after brute
force, T1078), level 12.

## Asset

lab-web, 192.0.2.10 — lab host only, no production data. Owner:
lab admin (synthetic). Business impact: none beyond the lab host.

## IoCs

| Indicator | Type | VirusTotal | AbuseIPDB | Verdict |
|-----------|------|------------|-----------|---------|
| 203.0.113.50 | ip | 7 malicious | 40/100 | High |
| example.test | domain | 0 malicious | - | Medium |

Enriched with `ioc-enricher` (synthetic offline fixtures). All
addresses are RFC 5737 documentation IPs; the domain is an
example.* domain.

## Timeline

- 02:11:07–02:12:38 UTC — 8 failed SSH logins for root from
  203.0.113.50. First line:
  `Sep 14 02:11:07 lab-web sshd[2105]: Failed password for root from 203.0.113.50 port 51141 ssh2`
- 02:12:38 UTC — rule 100100 fired (8th failed login in 120s).
- 02:13:20 UTC — successful root login from the same source
  (rule 100101):
  `Sep 14 02:13:20 lab-web sshd[2106]: Accepted password for root from 203.0.113.50 port 51150 ssh2`
- 02:14:02 UTC — new local user created:
  `Sep 14 02:14:02 lab-web useradd[2210]: new user: name=backupsvc, UID=1001, GID=1001, home=/home/backupsvc, shell=/bin/bash`
- 02:14:48 UTC — new user added to sudo group:
  `Sep 14 02:14:48 lab-web usermod[2231]: add 'backupsvc' to group 'sudo'`
- 02:15:10–02:15:28 UTC — 10 FortiGate deny events from
  203.0.113.50 to 192.0.2.10 (rule 100104).

## Actions taken

- 02:12 UTC — read the alert and added context: lab-web is a lab
  host, no production data.
- 02:14 UTC — enriched 203.0.113.50 and example.test with
  `ioc-enricher`: 203.0.113.50 is High (VT 7 malicious, AbuseIPDB
  40/100).
- 02:16 UTC — decided High per the severity guide (successful
  login after brute force) and opened this ticket.
- 02:20 UTC — escalated to L2 with the complete ticket (see
  Escalation).

## Escalation

SOC L2 (synthetic on-call), 02:20 UTC — accepted. L2 owns
containment: disable the `backupsvc` account, rotate the root
credential on lab-web, and confirm whether the host is rebuilt
or reimaged.

## Status

Escalated — handed to L2 with a complete ticket. Monitoring for
further activity from 203.0.113.50 until L2 closes the incident.

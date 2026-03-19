# Security Incident Report

## Incident Type
Brute Force Attack → Account Compromise

## Severity
Critical

## Affected System
Windows Server (Simulated)

## Indicators of Compromise (IOCs)
- Multiple failed logins (Event ID 4625)
- Successful login after failures (Event ID 4624)
- Privileged access (Event ID 4672)
- Source IP: 192.168.1.10

## Analysis Summary
The attacker performed multiple failed login attempts and eventually succeeded. After gaining access, elevated privileges were assigned to the compromised account.

## Response Actions
- Reset password for compromised account
- Disable account temporarily
- Block malicious IP address
- Review logs for lateral movement

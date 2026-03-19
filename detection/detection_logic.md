# Detection Logic

## Rule 1: Brute Force Detection
IF:
- 5 failed logins (Event ID 4625)
- Same IP
- Within short timeframe

THEN:
→ Alert: Possible Brute Force Attack

## Rule 2: Suspicious Login
IF:
- Successful login (Event ID 4624)
- After multiple failures

THEN:
→ Alert: Possible Account Compromise

## Rule 3: Privilege Escalation
IF:
- Event ID 4672
- After suspicious login

THEN:
→ Alert: Privilege Escalation Activity

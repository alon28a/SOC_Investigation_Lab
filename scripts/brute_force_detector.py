from collections import defaultdict

log_file = "../logs/windows_security_logs.txt"
failed_attempts = defaultdict(int)

with open(log_file, "r") as file:
    for line in file:
        if "4625" in line:
            ip = line.split("Source IP: ")[1].strip()
            failed_attempts[ip] += 1

print("=== Brute Force Detection Results ===")

for ip, count in failed_attempts.items():
    if count >= 3:
        print(f"[ALERT] Possible brute force attack from {ip} ({count} failed attempts)")

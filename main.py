import re

log_file = "sample.log"

failed_logins = {}

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            ip = re.findall(r'\d+\.\d+\.\d+\.\d+', line)
            if ip:
                ip = ip[0]
                failed_logins[ip] = failed_logins.get(ip, 0) + 1

# Detect brute force (threshold = 3)
for ip, count in failed_logins.items():
    if count > 3:
        print(f"⚠️ Possible brute-force attack from {ip} ({count} attempts)")
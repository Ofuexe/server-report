import csv
import json

CPU_LIMIT = 80  # percent

with open("servers.json") as f:
    servers = json.load(f)

rows = []
for s in servers:
    owner = (s.get("tags") or {}).get("owner")
    cpu = s.get("cpu", 0)
    rows.append({
        "name": s.get("name"),
        "status": s.get("status"),
        "cpu": cpu,
        "owner": owner or "",
        "no_owner": not owner,
        "high_cpu": cpu > CPU_LIMIT,
    })

running = sum(r["status"] == "running" for r in rows)
stopped = sum(r["status"] == "stopped" for r in rows)

print(f"Running: {running} | Stopped: {stopped}")
print("No owner tag:", [r["name"] for r in rows if r["no_owner"]])
print(f"CPU > {CPU_LIMIT}%:", [r["name"] for r in rows if r["high_cpu"]])

with open("report.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
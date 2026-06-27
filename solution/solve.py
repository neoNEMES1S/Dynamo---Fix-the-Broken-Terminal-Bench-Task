import json
import re
from collections import Counter
from pathlib import Path

log_path = Path("/app/access.log")
report_path = Path("/app/report.json")

paths = Counter()
ips = set()
total_requests = 0
request_re = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)\s+HTTP/[^"\s]+"')

with log_path.open(encoding="utf-8") as f:
    for raw_line in f:
        line = raw_line.strip()
        if not line:
            continue
        total_requests += 1
        parts = line.split()
        if parts:
            ips.add(parts[0])
        match = request_re.search(line)
        if match:
            paths[match.group(1)] += 1

report = {
    "total_requests": total_requests,
    "unique_ips": len(ips),
    "top_path": paths.most_common(1)[0][0] if paths else None,
}

with report_path.open("w", encoding="utf-8") as out:
    json.dump(report, out, sort_keys=True)
    out.write("\n")

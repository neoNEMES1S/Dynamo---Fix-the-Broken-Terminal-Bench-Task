# Access Log JSON Report

The working directory contains an Apache-style access log at `/app/access.log`. Create a JSON report at `/app/report.json` that summarizes the log.

## Success criteria

1. Write a valid JSON object to `/app/report.json` with exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
2. Set `total_requests` to the number of non-empty lines in `/app/access.log`.
3. Set `unique_ips` to the number of distinct client IP addresses, using the first whitespace-separated token on each non-empty log line as the IP address.
4. Set `top_path` to the most frequently requested path extracted from the quoted HTTP request on each log line. For example, `"GET /index.html HTTP/1.1"` has path `/index.html`. If there is a tie, any one of the tied paths is acceptable.

The expected report for the provided log is:

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```

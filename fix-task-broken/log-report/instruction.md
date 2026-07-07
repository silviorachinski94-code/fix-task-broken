An Apache-style access log is at `/app/access.log` in the working directory. Parse it and write a JSON summary report to `/app/report.json`.

Each log line begins with the client IP address and contains a quoted request line of the form `"METHOD /path PROTOCOL"`, for example:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Write `/app/report.json` as a single JSON object with exactly these three keys:

- `total_requests` (integer): the number of log lines (ignore blank lines).
- `unique_ips` (integer): the count of distinct client IP addresses (the first field of each line).
- `top_path` (string): the request path (the second token inside the quoted request line) that appears most often.

Success criteria:

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of non-blank lines in the log.
3. `unique_ips` equals the number of distinct client IPs.
4. `top_path` is the most frequently requested path.

# Access Log Report

Analyze the Apache-style access log located at `/app/access.log`.

Create `/app/report.json` as a valid JSON object that satisfies all of the following success criteria:

1. The report must contain exactly these three keys: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must be the number of non-empty request lines in `/app/access.log`.
3. `unique_ips` must be the number of distinct client IP addresses appearing at the beginning of the request lines.
4. `top_path` must be the requested URL path that appears most frequently in the log.

For the supplied access log, the completed report should represent:
- `total_requests`: 6
- `unique_ips`: 3
- `top_path`: `/index.html`

Do not modify `/app/access.log`.
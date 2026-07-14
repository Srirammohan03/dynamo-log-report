# Access Log Report

Analyze the Apache-style access log located at `/app/access.log` and write the results as valid JSON to `/app/report.json`.

Your solution must satisfy all of the following success criteria:

1. The `total_requests` field in `/app/report.json` must contain the total number of non-empty request lines in `/app/access.log`.

2. The `unique_ips` field in `/app/report.json` must contain the number of distinct client IP addresses in `/app/access.log`.

3. The `top_path` field in `/app/report.json` must contain the request path that occurs most frequently in `/app/access.log`.

The final `/app/report.json` file must be valid JSON with the following structure:

```json
{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}
```

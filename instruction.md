# Access Log Summary

Analyze the Apache-style access log located at `/app/access.log` and write the completed summary report to `/app/report.json`.

Success criteria:

1. `/app/report.json` must exist and contain a valid JSON object.# Access Log Summary

Analyze the Apache-style access log located at `/app/access.log` and write the completed summary report to `/app/report.json`.

Success criteria:

1. `/app/report.json` must exist and contain a valid JSON object.
2. The JSON object must contain exactly these three keys: `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` must be an integer equal to the number of non-empty request records in `/app/access.log`.
4. `unique_ips` must be an integer equal to the number of distinct client IP addresses. The client IP address is the first whitespace-separated field of each non-empty record.
5. `top_path` must be a string containing the most frequently requested path from the HTTP request sections of the log. If multiple paths have the same highest frequency, use the path that appears first in the log.

You have 120 seconds to complete the task.
2. The JSON object must contain exactly these three keys: `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` must be an integer equal to the number of non-empty request records in `/app/access.log`.
4. `unique_ips` must be an integer equal to the number of distinct client IP addresses. The client IP address is the first whitespace-separated field of each non-empty record.
5. `top_path` must be a string containing the most frequently requested path from the HTTP request sections of the log. If multiple paths have the same highest frequency, use the path that appears first in the log.

You have 120 seconds to complete the task.

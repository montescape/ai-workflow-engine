from core.router import route
import json

inputs = [
    # SECURITY
    "Multiple failed SSH login attempts detected",
    "Unauthorized access attempt - admin panel",
    "Access denied - Internal API",
    # API / INFRA
    "API gateway returning 502 errors",
    "Database connection timeout in production",
    # PERFORMANCE
    "High latency between services",
    "Memory spike in backend service",
    # TASKS
    "Refactor logging module",
    "Deploy new API version",
]

for i in inputs:
    result = route(i)

    print("\nINPUT:", i)
    print("RESULT:", result)
    print("JSON:", json.dumps(result))

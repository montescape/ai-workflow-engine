def route(text: str):
    text = text.lower()

    # SECURITY INCIDENTS (highest priority)
    if "unauthorized" in text or "access denied" in text or "failed ssh" in text:
        return {
            "type": "incident",
            "priority": "high",
            "action": "security_triage"
        }
    # API / INFRA INCIDENTS
    if "timeout" in text or "error" in text or "gateway" in text:
        return {
            "type": "incident",
            "priority": "high",
            "action": "oncall"
        }
    # PERFORMANCE / DEGRADATION
    if "latency" in text or "memory" in text or "packet loss" in text:
        return {
            "type": "incident",
            "priority": "medium",
            "action": "investigate"
        }
    
    return {
        "type": "task",
        "priority": "low",
        "action": "backlog"
    }
from typing import Dict, Any


def normalize_metric(metric: str) -> str:
    """
    Normalize metric names coming from different monitoring systems.
    """

    if not metric:
        return ""

    metric = metric.strip().lower()

    metric_mapping = {
        "percentage cpu": "CPU",
        "cpu": "CPU",
        "percentage disk": "Disk",
        "disk": "Disk",
        "http 500": "HTTP 500",
        "http 500 errors": "HTTP 500",
        "connection failures": "Connection Failures",
        "response time": "Response Time"
    }

    return metric_mapping.get(metric, metric)


def determine_severity(incident: Dict[str, Any]) -> str:
    """
    Determine incident severity using predefined CloudOps rules.
    """

    metric = normalize_metric(incident.get("metric"))
    value = incident.get("value", 0)

    if metric == "CPU":
        if value >= 95:
            return "P1"
        elif value >= 90:
            return "P2"
        elif value >= 80:
            return "P3"
        else:
            return "P4"

    if metric == "HTTP 500":
        if value >= 30:
            return "P1"
        elif value >= 20:
            return "P2"
        elif value >= 10:
            return "P3"
        else:
            return "P4"

    if metric == "Connection Failures":
        if value >= 50:
            return "P1"
        elif value >= 30:
            return "P2"
        elif value >= 10:
            return "P3"
        else:
            return "P4"

    if metric == "Disk":
        if value >= 95:
            return "P1"
        elif value >= 90:
            return "P2"
        elif value >= 80:
            return "P3"
        else:
            return "P4"

    if metric == "Response Time":
        if value >= 5000:
            return "P1"
        elif value >= 3000:
            return "P2"
        elif value >= 2000:
            return "P3"
        else:
            return "P4"

    return "P4"


def determine_category(incident: Dict[str, Any]) -> str:
    """
    Determine the operational category of an incident.
    """

    resource_type = incident.get("resource_type")
    metric = normalize_metric(incident.get("metric"))

    if resource_type == "Virtual Machine":
        if metric == "CPU":
            return "Infrastructure"

        elif metric == "Disk":
            return "Storage"

    if resource_type == "App Service":
        return "Application"

    if resource_type == "Azure SQL":
        return "Database"

    return "Unknown"


def determine_runbook(incident: Dict[str, Any]) -> str:
    """
    Map an incident to a predefined operational runbook.
    """

    metric = normalize_metric(incident.get("metric"))

    runbook_mapping = {
        "CPU": "RB-VM-CPU-001",
        "Disk": "RB-DISK-SPACE-001",
        "HTTP 500": "RB-APP-HEALTH-001",
        "Connection Failures": "RB-SQL-CONNECTION-001",
        "Response Time": "RB-APP-PERFORMANCE-001"
    }

    return runbook_mapping.get(
        metric,
        "RB-GENERIC-001"
    )


def analyze_incident_rules(
    incident: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Run all deterministic incident analysis rules.
    """

    severity = determine_severity(incident)
    category = determine_category(incident)
    runbook = determine_runbook(incident)

    return {
        "id": incident.get("id"),
        "resource": incident.get("resource"),
        "resource_type": incident.get("resource_type"),
        "alert": incident.get("alert"),
        "severity": severity,
        "category": category,
        "runbook": runbook,
        "status": incident.get("status"),
        "requires_human_approval": True,
        "automated_action_allowed": False
    }
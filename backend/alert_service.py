def parse_azure_monitor_alert(alert: dict) -> dict:
    """
    Convert an Azure Monitor metric alert
    into the internal CloudOps incident format.
    """

    essentials = alert["data"]["essentials"]

    condition = (
        alert["data"]
        ["alertContext"]
        ["condition"]
        ["allOf"][0]
    )

    resource_id = essentials["targetResource"]

    resource_name = resource_id.split("/")[-1]

    metric_name = condition["metricName"]

    # Normalize Azure metric name
    if metric_name == "Percentage CPU":
        metric_name = "CPU"

    metric_value = condition["metricValue"]

    threshold = condition["threshold"]  

    description = essentials["description"]

    # Prefer the shorter Azure alert ID
    # instead of the long Azure resource path.
    incident_id = essentials.get(
        "originAlertId",
        essentials.get("alertId")
    )

    return {
        "id": incident_id,
        "resource": resource_name,
        "resource_type": "Virtual Machine",
        "alert": description,
        "metric": metric_name,
        "value": metric_value,
        "threshold": threshold,
        "duration": "15 minutes",
        "timestamp": essentials["firedDateTime"],
        "status": "Open"
    }
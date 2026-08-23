from typing import Optional

from fastapi import FastAPI, HTTPException

from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from .ai_service import analyze_incident
from .alert_service import parse_azure_monitor_alert
from .incident_db import (
    initialize_database,
    add_approval_columns,
    save_incident,
    resolve_incident,
    approve_incident
)

app = FastAPI(
    title="CloudOps AI Incident Copilot",
    description="AI-assisted Azure CloudOps incident analysis system",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
initialize_database()

class IncidentRequest(BaseModel):

    id: str
    resource: str
    resource_type: str

    alert: str
    metric: str
    value: float

    duration: Optional[str] = None
    timestamp: Optional[str] = None
    status: Optional[str] = "Open"


@app.get("/")
def root():

    return {
        "service": "CloudOps AI Incident Copilot",
        "status": "running"
    }


@app.post("/analyze")
def analyze(request: IncidentRequest):

    try:

        incident = request.model_dump()

        result = analyze_incident(incident)

        return result

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

@app.post("/azure-alert")
def receive_azure_alert(alert: dict):

    incident = parse_azure_monitor_alert(alert)

    result = analyze_incident(incident)

    save_incident(
        result["incident"],
        result["ai_analysis"]
    )

    return result


@app.post("/incidents/{incident_id}/resolve")
def resolve_incident_endpoint(incident_id: str):

    result = resolve_incident(incident_id)

    if not result["success"]:

        if result["reason"] == "Incident not found":
            raise HTTPException(
                status_code=404,
                detail=result["reason"]
            )

        raise HTTPException(
            status_code=403,
            detail=result["reason"]
        )

    return {
        "message": "Incident resolved successfully",
        "incident_id": incident_id,
        "status": "Resolved",
        "mttr_minutes": result["mttr_minutes"]
    }

@app.get("/incidents")
def get_incidents():

    import sqlite3

    connection = sqlite3.connect(
        "data/cloudops.db"
    )

    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
        incident_id,
        resource,
        resource_type,
        alert,
        severity,
        category,
        runbook,
        status,
        approval_status,
        approved_at,
        detected_at,
        resolved_at,
        mttr_minutes,
        ai_analysis
    FROM incidents
    ORDER BY detected_at DESC
""")

    incidents = [
        dict(row)
        for row in cursor.fetchall()
    ]

    connection.close()

    return {
        "total_incidents": len(incidents),
        "incidents": incidents
    }

@app.post("/incidents/{incident_id}/approve")
def approve_incident_endpoint(incident_id: str):

    success = approve_incident(incident_id)

    if not success:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return {
        "message": "Incident action approved",
        "incident_id": incident_id,
        "approval_status": "Approved"
    }
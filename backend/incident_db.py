import sqlite3
import os
from datetime import datetime


PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATABASE_PATH = os.path.join(
    PROJECT_ROOT,
    "data",
    "cloudops.db"
)


def get_connection():
    """
    Create a connection to the CloudOps SQLite database.
    """

    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    """
    Create the incidents table if it doesn't exist.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (

            incident_id TEXT PRIMARY KEY,
            resource TEXT,
            resource_type TEXT,
            alert TEXT,
            severity TEXT,
            category TEXT,
            runbook TEXT,
            status TEXT,
            detected_at TEXT,
            resolved_at TEXT,
            mttr_minutes REAL,
            ai_analysis TEXT

        )
    """)

    connection.commit()
    connection.close()

def add_approval_columns():
    """
    Add human approval fields to the incidents table
    if they don't already exist.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(incidents)")
    columns = [row[1] for row in cursor.fetchall()]

    if "approval_status" not in columns:
        cursor.execute("""
            ALTER TABLE incidents
            ADD COLUMN approval_status TEXT DEFAULT 'Pending'
        """)

    if "approved_at" not in columns:
        cursor.execute("""
            ALTER TABLE incidents
            ADD COLUMN approved_at TEXT
        """)

    connection.commit()
    connection.close()

def save_incident(
    incident: dict,
    ai_analysis: str
):
    """
    Save a new incident to the database.
    """

    connection = get_connection()
    cursor = connection.cursor()

    detected_at = datetime.now().isoformat()

    cursor.execute("""
        INSERT OR REPLACE INTO incidents (

            incident_id,
            resource,
            resource_type,
            alert,
            severity,
            category,
            runbook,
            status,
            detected_at,
            ai_analysis

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        incident.get("id"),
        incident.get("resource"),
        incident.get("resource_type"),
        incident.get("alert"),
        incident.get("severity"),
        incident.get("category"),
        incident.get("runbook"),
        incident.get("status"),
        detected_at,
        ai_analysis

    ))

    connection.commit()
    connection.close()


def resolve_incident(incident_id: str):
    """
    Resolve an incident only after human approval.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT detected_at, approval_status
        FROM incidents
        WHERE incident_id = ?
    """, (incident_id,))

    row = cursor.fetchone()

    if not row:
        connection.close()
        return {
            "success": False,
            "reason": "Incident not found"
        }

    detected_at = datetime.fromisoformat(row[0])
    approval_status = row[1]

    # Safety check
    if approval_status != "Approved":
        connection.close()

        return {
            "success": False,
            "reason": "Human approval is required before resolution"
        }

    resolved_at = datetime.now()

    mttr_minutes = (
        resolved_at - detected_at
    ).total_seconds() / 60

    cursor.execute("""
        UPDATE incidents
        SET
            status = ?,
            resolved_at = ?,
            mttr_minutes = ?
        WHERE incident_id = ?
    """, (
        "Resolved",
        resolved_at.isoformat(),
        mttr_minutes,
        incident_id
    ))

    connection.commit()
    connection.close()

    return {
        "success": True,
        "mttr_minutes": round(mttr_minutes, 2)
    }

def approve_incident(incident_id: str):
    """
    Approve the recommended action for an incident.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT incident_id
        FROM incidents
        WHERE incident_id = ?
    """, (incident_id,))

    row = cursor.fetchone()

    if not row:
        connection.close()
        return False

    approved_at = datetime.now().isoformat()

    cursor.execute("""
        UPDATE incidents
        SET
            approval_status = ?,
            approved_at = ?
        WHERE incident_id = ?
    """, (
        "Approved",
        approved_at,
        incident_id
    ))

    connection.commit()
    connection.close()

    return True

if __name__ == "__main__":

    initialize_database()
    add_approval_columns()

    print(
        "CloudOps database initialized successfully."
    )
const API_URL = "http://127.0.0.1:8000";

let currentIncident = null;


/* =========================
   LOAD INCIDENTS
========================= */

async function loadIncidents() {

    try {

        const response = await fetch(
            `${API_URL}/incidents`
        );

        if (!response.ok) {
            throw new Error(
                `HTTP error: ${response.status}`
            );
        }

        const data = await response.json();

        console.log(
            "Incidents API response:",
            data
        );

        updateStatistics(data.incidents);

        displayIncidents(data.incidents);

    } catch (error) {

        console.error(
            "Failed to load incidents:",
            error
        );

    }
}


/* =========================
   DASHBOARD STATISTICS
========================= */

function updateStatistics(incidents) {

    const total = incidents.length;

    const open = incidents.filter(
        incident =>
            incident.status === "Open"
    ).length;

    const resolved = incidents.filter(
        incident =>
            incident.status === "Resolved"
    ).length;


    const mttrValues = incidents

        .filter(
            incident =>
                incident.mttr_minutes !== null &&
                incident.mttr_minutes !== undefined
        )

        .map(
            incident =>
                Number(incident.mttr_minutes)
        );


    let averageMTTR = 0;


    if (mttrValues.length > 0) {

        averageMTTR =
            mttrValues.reduce(
                (a, b) => a + b,
                0
            ) / mttrValues.length;

    }


    document.getElementById(
        "totalIncidents"
    ).textContent = total;


    document.getElementById(
        "openIncidents"
    ).textContent = open;


    document.getElementById(
        "resolvedIncidents"
    ).textContent = resolved;


    document.getElementById(
        "averageMTTR"
    ).textContent =
        averageMTTR.toFixed(2) + " min";
}


/* =========================
   DISPLAY INCIDENTS
========================= */

function displayIncidents(incidents) {

    const table =
        document.getElementById(
            "incidentTable"
        );

    table.innerHTML = "";


    incidents.forEach(incident => {

        const row =
            document.createElement("tr");


        const severity =
            incident.severity
                ? incident.severity.toLowerCase()
                : "p4";


        const status =
            incident.status
                ? incident.status.toLowerCase()
                : "open";


        const approval =
            incident.approval_status ||
            "Pending";


        const approvalClass =
            approval === "Approved"
                ? "approval-approved"
                : "approval-pending";


        row.innerHTML = `

            <td>
                <strong>
                    ${incident.incident_id || "N/A"}
                </strong>
            </td>

            <td>
                ${incident.resource || "N/A"}
            </td>

            <td>
                <span class="badge severity-${severity}">
                    ${incident.severity || "P4"}
                </span>
            </td>

            <td>
                ${incident.category || "Unknown"}
            </td>

            <td>
                ${incident.runbook || "N/A"}
            </td>

            <td>
                <span class="badge status-${status}">
                    ${incident.status || "Open"}
                </span>
            </td>

            <td>
                <span class="badge ${approvalClass}">
                    ${approval}
                </span>
            </td>

            <td>
                ${
                    incident.mttr_minutes !== null &&
                    incident.mttr_minutes !== undefined
                    ? Number(incident.mttr_minutes).toFixed(2) + " min"
                    : "-"
                }
            </td>
        `;


        row.onclick = () => {

            showIncidentDetails(
                incident
            );

        };


        table.appendChild(row);

    });
}


/* =========================
   SHOW INCIDENT DETAILS
========================= */

function showIncidentDetails(incident) {

    currentIncident = incident;


    const analysis =
        document.getElementById(
            "analysis"
        );


    const approvalStatus =
        incident.approval_status ||
        "Pending";


    const approved =
        approvalStatus === "Approved";


    const resolved =
        incident.status === "Resolved";


    analysis.innerHTML = `

        <div class="incident-details">

            <h3>
                ${incident.incident_id || "Unknown Incident"}
            </h3>


            <div class="alert-box">

                <strong>Alert:</strong>

                <p>
                    ${incident.alert || "No alert description available."}
                </p>

            </div>


            <div class="detail-grid">

                <div class="detail-box">

                    <span class="detail-label">
                        Resource
                    </span>

                    <span class="detail-value">
                        ${incident.resource || "N/A"}
                    </span>

                </div>


                <div class="detail-box">

                    <span class="detail-label">
                        Severity
                    </span>

                    <span class="detail-value">
                        ${incident.severity || "N/A"}
                    </span>

                </div>


                <div class="detail-box">

                    <span class="detail-label">
                        Category
                    </span>

                    <span class="detail-value">
                        ${incident.category || "N/A"}
                    </span>

                </div>


                <div class="detail-box">

                    <span class="detail-label">
                        Runbook
                    </span>

                    <span class="detail-value">
                        ${incident.runbook || "N/A"}
                    </span>

                </div>


                <div class="detail-box">

                    <span class="detail-label">
                        Status
                    </span>

                    <span class="detail-value">
                        ${incident.status || "N/A"}
                    </span>

                </div>


                <div class="detail-box">

                    <span class="detail-label">
                        MTTR
                    </span>

                    <span class="detail-value">
                        ${
                            incident.mttr_minutes !== null &&
                            incident.mttr_minutes !== undefined
                            ? Number(incident.mttr_minutes).toFixed(2) + " min"
                            : "Not available"
                        }
                    </span>

                </div>

            </div>

        </div>


        <hr>


        <h3>
            🤖 AI Incident Analysis
        </h3>


        <div class="ai-analysis">

            ${formatAIAnalysis(
                incident.ai_analysis
            )}

        </div>


        <div class="action-buttons">

            <button
                class="approve-btn"
                onclick="approveIncident()"
                ${approved || resolved ? "disabled" : ""}
            >
                ${
                    approved
                    ? "✓ Action Approved"
                    : "✓ Approve AI Action"
                }
            </button>


            <button
                class="resolve-btn"
                onclick="resolveIncident()"
                ${!approved || resolved ? "disabled" : ""}
            >
                ${
                    resolved
                    ? "✓ Incident Resolved"
                    : "Resolve Incident"
                }
            </button>

        </div>

    `;
}


/* =========================
   APPROVE INCIDENT
========================= */

async function approveIncident() {

    if (!currentIncident) {

        alert(
            "Please select an incident first."
        );

        return;
    }


    const incidentId =
        currentIncident.incident_id;


    try {

        const response = await fetch(

            `${API_URL}/incidents/${encodeURIComponent(incidentId)}/approve`,

            {
                method: "POST"
            }

        );


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail ||
                "Approval failed"
            );

        }


        alert(
            "AI-recommended action approved."
        );


        await loadIncidents();


        const updatedIncident =
            await getIncidentById(
                incidentId
            );


        if (updatedIncident) {

            showIncidentDetails(
                updatedIncident
            );

        }

    } catch (error) {

        console.error(
            "Approval error:",
            error
        );

        alert(
            error.message
        );

    }
}


/* =========================
   RESOLVE INCIDENT
========================= */

async function resolveIncident() {

    if (!currentIncident) {

        alert(
            "Please select an incident first."
        );

        return;
    }


    if (
        currentIncident.approval_status !==
        "Approved"
    ) {

        alert(
            "Human approval is required before resolution."
        );

        return;
    }


    const incidentId =
        currentIncident.incident_id;


    try {

        const response = await fetch(

            `${API_URL}/incidents/${encodeURIComponent(incidentId)}/resolve`,

            {
                method: "POST"
            }

        );


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail ||
                "Resolution failed"
            );

        }


        alert(
            `Incident resolved successfully.\nMTTR: ${data.mttr_minutes} minutes`
        );


        await loadIncidents();


        const updatedIncident =
            await getIncidentById(
                incidentId
            );


        if (updatedIncident) {

            showIncidentDetails(
                updatedIncident
            );

        }

    } catch (error) {

        console.error(
            "Resolution error:",
            error
        );

        alert(
            error.message
        );

    }
}


/* =========================
   FIND INCIDENT
========================= */

async function getIncidentById(incidentId) {

    try {

        const response = await fetch(
            `${API_URL}/incidents`
        );


        const data =
            await response.json();


        return data.incidents.find(
            incident =>
                incident.incident_id === incidentId
        );

    } catch (error) {

        console.error(
            "Failed to find incident:",
            error
        );

        return null;
    }
}


/* =========================
   FORMAT AI ANALYSIS
========================= */

function formatAIAnalysis(text) {

    if (!text) {

        return `
            <p>
                No AI analysis available.
            </p>
        `;

    }


    const sections = [

        "INCIDENT SUMMARY",
        "PROBABLE CAUSE",
        "EVIDENCE",
        "RECOMMENDED INVESTIGATION",
        "RECOMMENDED ACTION FOR HUMAN APPROVAL",
        "VALIDATION",
        "ESCALATION",
        "CONFIDENCE"

    ];


    let formatted = text;


    sections.forEach(section => {

        const regex =
            new RegExp(
                section + ":",
                "gi"
            );


        formatted =
            formatted.replace(
                regex,
                `<h4>${section}</h4>`
            );

    });


    formatted =
        formatted.replace(
            /\n/g,
            "<br>"
        );


    return formatted;
}


/* =========================
   INITIAL LOAD
========================= */

loadIncidents();

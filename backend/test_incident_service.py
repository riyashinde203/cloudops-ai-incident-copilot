import json
from incident_service import analyze_incident_rules


with open("../data/incidents.json", "r") as file:
    incidents = json.load(file)


for incident in incidents:
    result = analyze_incident_rules(incident)

    print("=" * 50)
    print(f"Incident: {result['incident_id']}")
    print(f"Resource: {result['resource']}")
    print(f"Severity: {result['severity']}")
    print(f"Category: {result['category']}")
    print(f"Runbook: {result['runbook']}")
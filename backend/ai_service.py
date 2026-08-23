import json
import os
import requests

from .incident_service import analyze_incident_rules
from .rag_service import search_runbooks


OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2:3b"


def call_ollama(prompt: str) -> str:
    """
    Send a prompt to the local Ollama model.
    """

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"]


def analyze_incident(incident):
    """
    Analyze an incident using deterministic rules,
    RAG and the local LLM.
    """

    # -----------------------------------------
    # STEP 1: Deterministic incident analysis
    # -----------------------------------------

    rule_analysis = analyze_incident_rules(incident)

    # -----------------------------------------
    # STEP 2: Search the knowledge base
    # -----------------------------------------

    query = (
        f"{incident.get('resource_type')} "
        f"{incident.get('alert')} "
        f"{incident.get('metric')} "
        f"{incident.get('value')}"
    )

    search_results = search_runbooks(
        query,
        number_of_results=1
    )

    documents = search_results.get("documents", [[]])[0]
    metadatas = search_results.get("metadatas", [[]])[0]

    knowledge_context = ""

    for i, document in enumerate(documents):

        filename = metadatas[i]["filename"]

        knowledge_context += (
            f"\n--- {filename} ---\n"
            f"{document}\n"
        )

    # -----------------------------------------
    # STEP 3: Build the AI prompt
    # -----------------------------------------

    prompt = f"""
You are an experienced CloudOps incident response assistant.

Analyze the following Azure infrastructure incident.

IMPORTANT RULES:

1. Use the incident information provided.
2. Use the supplied runbook as the primary troubleshooting source.
3. Do not invent Azure services, metrics, evidence, or remediation steps.
4. Do not claim that an action has been performed.
5. Do not recommend terminating processes, deleting files, restarting production systems, changing firewall rules, changing IAM permissions, or modifying infrastructure automatically.
6. Recommendations must be safe, reversible, and suitable for human approval.
7. Clearly distinguish observed evidence from possible causes.
8. Do not change the severity determined by the operational rules.
9. If there is insufficient information, explicitly say so.
10. Do not make a definitive root-cause claim unless the evidence supports it.

INCIDENT INFORMATION:

{json.dumps(rule_analysis, indent=2)}

ORIGINAL ALERT:

{incident.get('alert')}

METRIC:

{incident.get('metric')}

VALUE:

{incident.get('value')}

DURATION:

{incident.get('duration')}

KNOWLEDGE BASE:

{knowledge_context}

Return your response using exactly these sections:

INCIDENT SUMMARY:
PROBABLE CAUSE:
EVIDENCE:
RECOMMENDED INVESTIGATION:
RECOMMENDED ACTION FOR HUMAN APPROVAL:
VALIDATION:
ESCALATION:
CONFIDENCE:

Confidence must be a number between 0 and 100.
"""

    # -----------------------------------------
    # STEP 4: Ask Ollama
    # -----------------------------------------

    ai_response = call_ollama(prompt)

    # -----------------------------------------
    # STEP 5: Combine everything
    # -----------------------------------------

    return {
        "incident": rule_analysis,
        "knowledge_sources": [
            metadata["filename"]
            for metadata in metadatas
        ],
        "ai_analysis": ai_response
    }


if __name__ == "__main__":

    import os

    PROJECT_ROOT = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    INCIDENT_FILE = os.path.join(
        PROJECT_ROOT,
        "data",
        "incidents.json"
    )

    with open(
        INCIDENT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        incidents = json.load(file)

    # Test INC-1001
    incident = incidents[0]

    print("=" * 70)
    print("AI CLOUDOPS INCIDENT ANALYSIS")
    print("=" * 70)

    result = analyze_incident(incident)

    print("\nINCIDENT:")
    print(json.dumps(
        result["incident"],
        indent=2
    ))

    print("\nKNOWLEDGE SOURCES:")

    for source in result["knowledge_sources"]:
        print("-", source)

    print("\nAI ANALYSIS:")
    print(result["ai_analysis"])
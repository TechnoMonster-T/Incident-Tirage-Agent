from azure.identity import DefaultAzureCredential
import requests
import json
import os

FOUNDRY_ENDPOINT = os.environ.get("FOUNDRY_ENDPOINT")
PROJECT_ID = os.environ.get("FOUNDRY_PROJECT_ID")
AGENT_NAME = "Incident-Triage-Agent"

credential = DefaultAzureCredential()
token = credential.get_token("https://ai.azure.com/.default")

url = f"{FOUNDRY_ENDPOINT}/projects/{PROJECT_ID}/agents/{AGENT_NAME}:invoke"

headers = {
    "Authorization": f"Bearer {token.token}",
    "Content-Type": "application/json"
}

with open("../samples/sample_incident.json") as f:
    payload = json.load(f)

response = requests.post(url, headers=headers, json=payload)
print(json.dumps(response.json(), indent=2))

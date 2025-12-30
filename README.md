Below is a **full, hand-holding, enterprise-correct README** you can drop **as-is** into GitHub.
It assumes **ZERO prior knowledge** of:

* Azure
* Entra ID
* Azure AI Foundry
* Projects, agents, hubs
* Authentication

It explains **what**, **why**, and **how**, without magic jumps.

You can copy everything between the lines into `README.md`.

---

```markdown
# Incident Triage Agent – Azure AI Foundry (Beginner to POC)

This repository contains everything needed to recreate an **AI-based Incident Triage Agent**
using **Azure AI Foundry**, even if you have **no prior Azure or AI Foundry experience**.

The goal is to:
- Take structured incident data
- Send it to an AI agent
- Receive a **classification, routing suggestion, reasoning, and confidence**
- Without automation, without risk, without production writes

This is a **decision-support POC**, not an autonomous system.

---

## 0. What is being built (high level)

We are building an **AI agent** that:
- Analyzes ITSM incident details
- Suggests a category and assignment group
- Explains its reasoning
- Reports confidence

The AI **does NOT**:
- Update tickets
- Call ServiceNow
- Resolve incidents
- Perform actions automatically

Think of it as an **AI advisor**, not an executor.

---

## 1. Prerequisites (you must have these)

You need:

1. A **Microsoft account**
2. An **Azure account** (free trial is enough)
3. Access to **Azure AI Foundry**
4. Basic ability to run Python scripts

If you don’t have Azure yet, start here:

👉 https://azure.microsoft.com/free/

---

## 2. What is Microsoft Entra ID (important)

**Microsoft Entra ID** is Azure’s identity system.

You do NOT create it manually.

When you create:
- An Azure account
- Or sign into Azure Portal

👉 An **Entra ID tenant is automatically created**

This tenant:
- Represents your organization
- Manages users, permissions, and authentication
- Is REQUIRED for Azure AI Foundry

You don’t need to configure Entra ID deeply for this POC.
You just need to **sign in to Azure**.

---

## 3. Sign in to Azure Portal

1. Open: https://portal.azure.com
2. Sign in with your Microsoft account
3. If this is your first time:
   - Azure will guide you through subscription creation
   - Choose **Free Trial** if prompted

Once logged in, you have:
- An Azure subscription
- An Entra ID tenant

---

## 4. Open Azure AI Foundry (this is NOT Azure Portal)

Azure AI Foundry lives in a **separate portal**.

👉 Go to: https://ai.azure.com

If this opens successfully, you have access.

If you see access denied:
- Azure AI Foundry may not be enabled in your region
- Azure OpenAI access may be missing
- This is a tenant or subscription issue, not a repo issue

---

## 5. Key concepts (read this once)

### Hub
- A **Hub** is a shared AI environment
- Think: “AI platform space”
- Usually created once per org

### Project
- A **Project** is a specific AI use case
- Our use case = Incident Triage
- All agents live inside projects

### Agent
- An **Agent** is an AI with instructions, model, and behavior
- This repo defines ONE agent: `Incident-Triage-Agent`

---

## 6. Create a Hub

1. In https://ai.azure.com
2. Click **Create Hub**
3. Give it a name (example):
```

enterprise-ai-hub

```
4. Select:
- Subscription
- Resource group (create new if needed)
- Region (choose one that supports GPT models)
5. Click **Create**

This may take a few minutes.

---

## 7. Create a Project

1. Inside the Hub
2. Click **Create Project**
3. Name it:
```

incident-triage-poc

```
4. Create the project

This project is where the agent will live.

---

## 8. Import the Agent (THIS IS THE CORE STEP)

1. Open the Project
2. Click **Create Agent**
3. Switch to **YAML** view (important)
4. Open this file from the repo:

```

agent/incident-triage-agent.yaml

````

5. Copy **all contents**
6. Paste into the YAML editor
7. Click **Save**

You have now recreated the **same agent logic**.

---

## 9. Verify the Agent in Playground

1. Open the agent
2. Go to **Playground**
3. Ensure the model is set (e.g., GPT-4.1)
4. Use the sample incident below:

```json
{
  "incident_number": "INC001001",
  "short_description": "VPN connection dropping for multiple users",
  "description": "Several users report intermittent VPN disconnects since morning.",
  "category": "Network",
  "priority": "P2"
}
````

You should receive a **JSON response** with:

* predicted_category
* suggested_assignment_group
* reasoning
* confidence

If this works → agent is ready.

---

## 10. How code authentication works (important)

The Python code in this repo uses:

* **Microsoft Entra ID authentication**
* **No API keys**
* **No secrets**

When you run the code:

* Azure SDK automatically authenticates you
* Using your logged-in Azure identity

This is enterprise-safe and recommended.

---

## 11. Set environment variables (required for code)

You must tell the code **where your project lives**.

### Find these values

In Azure AI Foundry:

* Project Settings → Endpoints
* Copy:

  * Foundry Endpoint URL
  * Project ID

### Set them

#### On Linux / macOS

```bash
export FOUNDRY_ENDPOINT=https://<your-foundry-endpoint>
export FOUNDRY_PROJECT_ID=<your-project-id>
```

#### On Windows (PowerShell)

```powershell
setx FOUNDRY_ENDPOINT "https://<your-foundry-endpoint>"
setx FOUNDRY_PROJECT_ID "<your-project-id>"
```

Restart your terminal after setting these.

---

## 12. Run the code

### Install dependencies

```bash
pip install azure-identity requests
```

### Run

```bash
python code/invoke_agent.py
```

Expected output:

* JSON with category, assignment group, reasoning, confidence

---

## 13. What this repo intentionally does NOT do

This is important.

❌ No ServiceNow writes
❌ No automation
❌ No live incident handling
❌ No credentials stored
❌ No production changes

This is **by design**.

---

## 14. How to extend later (not now)

Once comfortable, you can:

* Add batch evaluation
* Add ServiceNow read-only integration
* Add confidence thresholds
* Add approval workflows

Do NOT rush these.

---

## 15. If something fails

Common issues:

* Azure OpenAI not enabled
* Region does not support model
* No permission to create resources

These are **Azure setup issues**, not repo issues.

---

## 16. Final mental model (remember this)

* Agent logic lives in **Azure AI Foundry**
* Code only sends input and receives output
* Identity is handled by **Entra ID**
* This separation is intentional and safe

---

## You are done 🎯

If you reached this point:

* You successfully recreated an enterprise AI agent
* Without copying credentials
* Without trial-and-error
* Without unsafe shortcuts

```

---

If you want, next we can:

- Add **architecture diagrams**
- Add **batch evaluation scripts**
- Add **ServiceNow mock integration**
- Add **security review notes**

Just say **“Next”**.
```

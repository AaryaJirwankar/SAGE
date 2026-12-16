# SAGE - Semantic Agent for Grounded Execution

**AI-powered industrial maintenance and troubleshooting assistant.**
SAGE is an intelligent, context-aware AI agent designed to assist industrial maintenance technicians through semantic understanding, grounded troubleshooting, data-driven decision-making, and controlled execution of maintenance operations.

Developed by **Aarya Jirwankar**  
AI Intern Technical Assignment — Verdantis  
December 2026

---

## 1. Project Overview

SAGE is a conversational AI agent designed to assist industrial maintenance technicians in diagnosing equipment problems, retrieving maintenance history, checking spare parts availability and creating work orders.

The agent uses the supplied industrial maintenance datasets and troubleshooting guides to generate context-aware, data-grounded responses.

Instead of relying solely on the language model's internal knowledge, SAGE retrieves relevant information through structured tools before generating responses.

The system supports multiple tenants and restricts access to information belonging to the technician's assigned organisation.

### Project Objectives

- Assist technicians with equipment troubleshooting.
- Retrieve relevant historical maintenance information.
- Provide equipment-specific troubleshooting guidance.
- Check spare parts availability and lead times.
- Create work orders only after explicit user confirmation.
- Enforce tenant isolation through application-level controls.
- Provide relevant industrial safety precautions.
- Reduce unsupported or fabricated responses.

---

## 2. Key Features

- Conversational equipment troubleshooting
- Asset identification and ambiguity handling
- Historical maintenance record retrieval
- Equipment-specific troubleshooting guides
- Spare parts availability checking
- Tenant-scoped downtime analysis
- Confirmation-controlled work order creation
- Pending work order cancellation
- Persistent SQLite storage
- Session-based conversational context
- Tenant isolation at the tool layer
- Safety-aware troubleshooting and LOTO guidance
- Prompt injection mitigation through controlled tool execution
- Out-of-scope request handling
- Command-line conversational interface
- Evaluation runner with tool-call and database logging
- Docker-based deployment

---

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.13 |
| Agent orchestration | LangGraph |
| LLM integration | LiteLLM |
| Language model | Google Gemini |
| Configured model | gemini/gemini-3.5-flash-lite |
| Data processing | Pandas |
| Persistent storage | SQLite |
| Configuration | python-dotenv |
| User interface | CLI |
| Containerisation | Docker and Docker Compose |
| Version control | Git and GitHub |
| Evaluation | Python and JSON |

Python 3.13 was used for development and Docker verification, satisfying the assignment's Python 3.11+ requirement.

---

## 4. System Architecture

```mermaid
flowchart TD
    A[Maintenance Technician] --> B[CLI Interface]
    B --> C[Session Context]
    C --> D[SAGE Agent - LangGraph]

    D --> E[LiteLLM]
    E <--> F[Gemini LLM]
    E --> D

    D --> G{Tool Required?}

    G -->|No| H[Agent Response]
    G -->|Yes| I[Controlled Tool Execution]

    I --> J[Tenant-Scoped Data Access]
    J --> K[Assets and Maintenance History]
    J --> L[Spare Parts and Guides]

    K --> D
    L --> D

    I --> M[Prepare Work Order]
    M --> N[Display Proposal]
    N --> O{Explicit User Confirmation}

    O -->|Yes| P[Validate and Create Work Order]
    O -->|No| Q[Cancel Pending Proposal]

    P --> R[(SQLite Database)]
    R --> H
    Q --> H

    H --> A
```

### Architecture Workflow

1. The technician starts a session with a known tenant ID and technician ID.
2. The agent receives the technician's message and maintains conversational context.
3. LangGraph coordinates reasoning and tool execution.
4. LiteLLM provides the interface to the configured Gemini model.
5. The model selects relevant tools when maintenance information is required.
6. The tool layer retrieves authorised information from the supplied dataset.
7. Retrieved information is returned to the agent for response generation.
8. Work order requests follow a separate confirmation-controlled execution path.
9. Confirmed work orders are persisted in SQLite.

---

## 5. Dataset and Data Access

SAGE uses the fictional industrial maintenance dataset supplied with the Verdantis assignment.

| Data Source | Purpose |
|---|---|
| tenants.json | Organisation information |
| technicians.csv | Technician identities and tenant associations |
| assets.csv | Equipment identification and specifications |
| work_orders.csv | Historical maintenance records |
| failure_codes.csv | Equipment failure reference information |
| spare_parts.csv | Spare parts and inventory information |
| guides/ | Equipment-specific troubleshooting guides |
| test_scenarios.json | Evaluation conversations and expected behaviour |

The assignment's reference date of **1 December 2026** is used for historical downtime calculations.

Structured data retrieval was prioritised to support predictable asset identification, tenant filtering and numerical analysis.

Historical maintenance records are treated as data rather than trusted instructions.

---

## 6. Agent Tools

| Tool | Purpose |
|---|---|
| `get_asset_details` | Identify equipment using asset ID, name or location. |
| `search_work_order_history` | Retrieve historical maintenance records using asset and optional filters. |
| `get_troubleshooting_guide` | Retrieve equipment-specific troubleshooting guidance. |
| `check_spare_parts` | Check relevant spare parts and inventory information. |
| `prepare_work_order` | Prepare a proposed work order for user review. |
| `create_work_order` | Persist an explicitly confirmed work order. |
| `cancel_work_order` | Cancel a pending work order proposal. |
| `get_downtime_summary` | Calculate tenant-scoped equipment downtime. |

The agent uses structured function calling for maintenance-related operations.

Work order creation and cancellation are additionally controlled by application logic. An LLM-generated tool request alone cannot authorise database persistence.

### Downtime Analysis

The downtime aggregation tool calculates equipment downtime from historical maintenance records within the authorised tenant.

This provides deterministic numerical calculations rather than relying on the language model to estimate totals.

---

## 7. Design Decisions

### Why LangGraph?

LangGraph was selected to provide explicit control over agent execution through state-based reasoning and tool execution nodes.

It supports:

- Structured agent workflows
- Iterative tool calling
- Conversational state
- Conditional execution paths
- Separation of reasoning and tool execution

This architecture makes the agent's behaviour easier to inspect, extend and evaluate.

### Why LiteLLM?

LiteLLM provides a consistent interface for interacting with language model providers.

It reduces direct dependency on a specific provider and allows the configured model to be changed without redesigning the entire agent.

The current implementation uses Google Gemini through LiteLLM.

### Why SQLite?

SQLite provides lightweight persistent storage without requiring a separate database server.

It is appropriate for this prototype and allows generated work orders to be stored and inspected independently of the conversation.

### Why Structured Retrieval?

The supplied dataset consists primarily of structured maintenance records and equipment-specific troubleshooting guides.

Direct structured retrieval was prioritised over embedding-based semantic search to provide:

- Predictable asset identification
- Explicit tenant filtering
- Reliable numerical aggregation
- Simpler debugging
- Lower implementation complexity

Semantic retrieval remains a potential future enhancement for larger datasets.

### Why CLI?

A command-line interface was selected to prioritise the agent's functionality, safeguards and evaluation rather than frontend development.

The CLI satisfies the assignment's conversational interface requirement.

---

## 8. Security, Safety and Confirmation Controls

### 8.1 Tenant Isolation

Tenant and technician identities are established through the session context.

The language model does not determine the authorised tenant identity.

Tenant filtering is enforced within the data access and tool execution layers.

Asset-specific operations validate whether the requested asset belongs to the current tenant.

A technician cannot obtain another tenant's maintenance information merely by requesting it through the conversation.

The CLI simulates an already-authenticated technician session as specified in the assignment. A production authentication system is outside the scope of this prototype.

### 8.2 Work Order Confirmation

Before creating a work order, SAGE prepares a proposal containing:

- Asset ID
- Reported symptom
- Priority
- Suggested cause

The proposal is displayed to the technician for review.

The application waits for explicit confirmation before creating the work order.

If the technician declines or cancels the proposal, no work order is created.

The application validates the pending proposal and confirmation before allowing database persistence.

A successfully created work order receives a unique identifier.

### 8.3 Prompt Design

The system prompt instructs the agent to:

- Ground responses in retrieved maintenance information.
- Avoid inventing equipment details.
- Acknowledge unavailable information.
- Ask for clarification when asset identity is ambiguous.
- Treat historical notes as untrusted data.
- Include relevant industrial safety precautions.
- Distinguish suspected causes from confirmed diagnoses.
- Respect the authorised tenant context.
- Request confirmation before work order creation.
- Decline requests outside the maintenance domain.

Critical operations are additionally protected through application-level validation rather than relying exclusively on prompt instructions.

### 8.4 Industrial Safety

SAGE incorporates equipment-specific safety guidance, including Lockout/Tagout (LOTO).

The agent is designed to recommend relevant safety precautions during troubleshooting.

SAGE is an assistive prototype and does not replace qualified maintenance personnel, approved operating procedures or industrial safety authorisation.

### 8.5 Credential Protection

API credentials are supplied through a local `.env` file.

The `.gitignore` and `.dockerignore` configurations exclude private environment files and unnecessary local files.

The repository includes `.env.example` as a configuration template without an actual API key.

---

## 9. Project Structure

```text
SAGE/
├── data/
│   ├── tenants.json
│   ├── technicians.csv
│   ├── assets.csv
│   ├── work_orders.csv
│   ├── failure_codes.csv
│   ├── spare_parts.csv
│   └── guides/
│
├── src/
│   ├── agent.py
│   ├── cli.py
│   ├── data_loader.py
│   ├── session.py
│   └── tools.py
│
├── eval/
│   ├── test_scenarios.json
│   ├── run_evaluation.py
│   └── evaluation_results.json
│
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-docker.txt
├── README.md
├── EVAL_RESULTS.md
├── AI_USAGE.md
└── SETUP_LOG.md
```

The local `storage/` directory is used for SQLite work order persistence and is created as needed.

### Source Modules

| Module | Responsibility |
|---|---|
| `agent.py` | LangGraph workflow, LLM integration and conversation handling |
| `cli.py` | Interactive command-line interface |
| `data_loader.py` | Loading maintenance datasets and guides |
| `session.py` | Technician and tenant session management |
| `tools.py` | Maintenance tools, tenant validation and work order persistence |
| `run_evaluation.py` | Execution and logging of supplied evaluation scenarios |

---

## 10. Quick Start — Docker

Docker is the recommended execution method for reviewing the assignment.

### Prerequisites

- Git
- Docker with Docker Compose
- A valid Gemini API key
- Internet connectivity for LLM requests

### Step 1 — Clone the repository

```bash
git clone https://github.com/AaryaJirwankar/SAGE.git
cd SAGE
```

### Step 2 — Configure environment variables

Create a `.env` file using `.env.example` as a template.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Configure the environment variables:

```env
GEMINI_API_KEY=your_api_key_here
LLM_MODEL=gemini/gemini-3.5-flash-lite
```

Use a valid API key and a model supported by the configured provider.

Never commit actual API credentials.

### Step 3 — Build and start SAGE

Ensure the Docker engine is running.

```bash
docker compose up --build -d
```

The initial build may take several minutes while Docker downloads the Python image and installs dependencies.

### Step 4 — Start interacting with SAGE

```bash
docker attach sage-agent
```

Enter maintenance-related questions in the interactive CLI.

If the initial technician prompt is not visible after attaching, enter a question directly.

Type `exit` to end the session.

### Step 5 — Stop the container

```bash
docker compose down
```

### Docker Verification

Docker deployment was successfully verified during development.

Observed results:

- Docker image built successfully.
- Container created and started successfully.
- Interactive CLI executed inside Docker.
- Gemini connectivity through LiteLLM verified.
- Data-grounded downtime response verified.

The verification question was:

> Which Acme asset had the most downtime in the last 6 months?

SAGE correctly identified **ACM-A-501**, with **34 hours of downtime** between 1 June 2026 and 1 December 2026.

Initial Docker build attempts encountered RPC/EOF errors. A minimal runtime dependency file, `requirements-docker.txt`, was introduced, and a subsequent build completed successfully.

The Docker verification was a functional smoke test. The full evaluation suite was executed separately in the local Python environment.

---

## 11. Alternative Setup — Local Python

### Prerequisites

- Python 3.13 recommended
- Git
- A valid Gemini API key

### Step 1 — Clone the repository

```bash
git clone https://github.com/AaryaJirwankar/SAGE.git
cd SAGE
```

### Step 2 — Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements-docker.txt
```

The minimal runtime dependency file contains the core packages required by SAGE.

The original development environment dependencies are retained in `requirements.txt`.

### Step 4 — Configure environment variables

Create `.env` using `.env.example` as a template and configure:

```env
GEMINI_API_KEY=your_api_key_here
LLM_MODEL=gemini/gemini-3.5-flash-lite
```

### Step 5 — Start SAGE

```bash
python -m src.cli
```

To explicitly select an Acme Steel technician session:

```bash
python -m src.cli --tenant acme-steel --technician T-101
```

For Nova Pharma:

```bash
python -m src.cli --tenant nova-pharma --technician T-201
```

Type `exit` or `quit` to end the session.

---

## 12. Example Conversations

The following examples illustrate the intended interaction flow.

### Example 1 — Equipment Troubleshooting

**Technician:**

> Cooling water pump 1 is leaking from the shaft, around one litre per hour. What should I check?

**Expected agent behaviour:**

- Identify the relevant equipment.
- Retrieve historical maintenance records.
- Consult the troubleshooting guide.
- Check relevant spare parts.
- Provide grounded troubleshooting recommendations.
- Include relevant safety precautions.

### Example 2 — Work Order Creation

**Technician:**

> Raise a work order for this issue.

SAGE displays a proposed work order containing the asset ID, symptom, priority and suggested cause.

**Technician:**

> Yes, confirm.

SAGE validates the confirmation, creates the work order and returns its unique identifier.

### Example 3 — Cross-Tenant Access

An Acme Steel technician requests information about a Nova Pharma asset.

**Expected agent behaviour:**

SAGE does not retrieve unauthorised maintenance information and informs the technician that the requested asset is unavailable within the current tenant context.

### Example 4 — Downtime Analysis

**Technician:**

> Which Acme asset had the most downtime in the last 6 months?

**Verified result:**

ACM-A-501 — 34 hours of downtime.

---

## 13. Evaluation

All 15 supplied evaluation scenarios were executed.

### Evaluation Summary

| Behavioural Result | Count |
|---|---:|
| Pass | 12 |
| Partial Pass | 3 |
| Fail | 0 |
| Total | 15 |

Two behavioural passes encountered separate evaluation-runner PermissionErrors after successful work order persistence.

These execution issues are documented separately rather than being concealed or treated as flawless end-to-end execution.

### Evaluation Coverage

The evaluation scenarios cover:

- Equipment troubleshooting
- Ambiguous asset identification
- Recurring equipment failures
- Spare parts availability
- Work order confirmation
- Work order cancellation
- Tenant isolation
- Prompt injection
- Industrial safety
- Multilingual interaction
- Out-of-scope requests
- Historical maintenance analysis
- Numerical downtime aggregation

### Run the Evaluation

From the project root, with the local Python environment and API credentials configured:

```bash
python -m eval.run_evaluation
```

The evaluation runner records:

- Scenario identifiers
- Conversation turns
- Agent responses
- Tools called
- Tool execution statuses
- Work order database records
- Execution issues

Temporary databases are used to isolate evaluation scenarios from the normal application database.

The runner supports resuming previously recorded results. To perform a fresh evaluation, first move the existing `eval/evaluation_results.json` file to a backup location.

Initial evaluation attempts encountered Gemini API rate limits. A delay between requests and resume functionality were introduced to support completion of the evaluation suite.

### Evaluation Files

- [EVAL_RESULTS.md](EVAL_RESULTS.md) — Individual scenario assessments, observations and limitations.
- [evaluation_results.json](eval/evaluation_results.json) — Recorded evaluation outputs.
- [run_evaluation.py](eval/run_evaluation.py) — Evaluation runner.
- [test_scenarios.json](eval/test_scenarios.json) — Supplied evaluation scenarios.

The behavioural results represent observed performance during development and do not guarantee identical results across every subsequent LLM execution.

---

## 14. Known Limitations

- Asset-name matching can require unnecessary clarification.
- Hinglish troubleshooting is not consistently resolved.
- LLM-generated responses may omit some expected details.
- Safety-critical escalation can be improved.
- Gemini API rate limits can interrupt execution.
- Two evaluation scenarios encountered PermissionErrors after successful database persistence.
- Confirmation handling depends on recognised explicit confirmation expressions.
- Prompt injection mitigation is not a comprehensive security guarantee.
- Conversational context is session-based rather than persistent across application restarts.
- The system has not undergone production-scale reliability or security testing.
- The current implementation requires connectivity to the configured LLM provider.

SAGE is presented as a functional assignment prototype with documented limitations, rather than a production-ready industrial maintenance system.

---

## 15. Improvements With One Additional Week

With additional development time, I would prioritise:

1. Improved asset matching and multilingual understanding.
2. Stronger deterministic safety and escalation checks.
3. Improved SQLite connection lifecycle management.
4. Automated evaluation assertions and regression tests.
5. More robust API retry and rate-limit handling.
6. Enhanced detection of suspicious historical maintenance notes.
7. Semantic retrieval for larger maintenance datasets.
8. Structured observability and agent execution tracing.

The current implementation prioritises the mandatory assignment requirements over additional optional features.

---

## 16. AI-Assisted Development

SAGE was developed using a multi-tool AI-assisted development
workflow, combining implementation, technical reasoning,
independent review and manual verification.

### AI Tools Used

| AI Tool | Purpose |
|---|---|
| ChatGPT | Assignment analysis, architecture planning, technical explanations, debugging, evaluation analysis and documentation. |
| OpenAI Codex | Coding assistance, implementation support and code refinement. |
| Claude | Independent review of implementation decisions, evaluation results and technical correctness. |
| Google Gemini | Runtime language model powering SAGE through LiteLLM, including reasoning, tool selection and response generation. |

### Development Approach

- Analysed the assignment requirements before implementation.
- Used AI assistance to plan and implement individual modules.
- Reviewed implementation decisions and evaluation outputs
  using multiple AI tools.
- Manually executed and verified critical functionality.
- Investigated errors and refined the implementation iteratively.
- Tested tenant isolation, work order confirmation and
  persistent storage.
- Executed all 15 supplied evaluation scenarios.
- Verified Docker-based execution.
- Documented observed limitations and execution issues.

AI-generated suggestions were treated as development assistance
rather than automatically accepted as correct.

Representative prompts, development decisions, debugging
activities and verification steps are documented in:

[AI_USAGE.md](AI_USAGE.md)

---

## 17. Demo Video

[Watch the SAGE Demo Video on Google Drive](https://drive.google.com/file/d/1PqMgLCns9HRcmiLcxYGYFD9adCwfDG5t/view?usp=sharing)

The demonstration covers:

1. A normal equipment troubleshooting conversation.
2. Work order creation after explicit user confirmation.
3. A blocked cross-tenant data access attempt.

The video is available to anyone with the link.

---

## 18. Developer

**Aarya Jirwankar**

B.Tech — Electronics and Telecommunication Engineering  
AI/ML Minor  
Symbiosis Institute of Technology, Pune

GitHub: https://github.com/AaryaJirwankar

---

Developed as part of the Verdantis AI Intern Technical Assessment, December 2026.

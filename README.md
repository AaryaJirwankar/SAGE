
# SAGE — Technician Troubleshooting AI Agent

**AI-powered industrial maintenance and troubleshooting assistant**

Developed by **Aarya Jirwankar**  
AI Intern Technical Assignment — Verdantis  
December 2026

---

## 1. Project Overview

SAGE is a conversational AI agent designed to assist industrial
maintenance technicians in diagnosing equipment problems,
retrieving maintenance history, checking spare parts availability
and creating work orders.

The agent uses the supplied industrial maintenance datasets
and troubleshooting guides to provide context-aware,
data-grounded responses.

Rather than relying solely on the language model's knowledge,
SAGE retrieves relevant information through structured tools
before generating responses.

The system supports multiple tenants and restricts access
to data belonging to the technician's assigned organisation.

## 2. Key Features

- Conversational equipment troubleshooting
- Asset identification and ambiguity handling
- Historical maintenance record retrieval
- Equipment-specific troubleshooting guides
- Spare parts availability and lead-time checking
- Tenant-scoped downtime analysis
- Confirmation-controlled work order creation
- Work order cancellation
- Persistent SQLite storage
- Session-based conversational context
- Tenant isolation at the tool layer
- Safety-aware troubleshooting and LOTO guidance
- Prompt injection resistance through prompt constraints
  and controlled tool execution
- Command-line conversational interface
- Evaluation runner with tool-call and database logging

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Agent orchestration | LangGraph |
| LLM integration | LiteLLM |
| Language model | Google Gemini |
| Data processing | Pandas |
| Persistent storage | SQLite |
| Configuration | python-dotenv |
| User interface | CLI |
| Containerisation | Docker Compose — verification pending |
| Version control | Git and GitHub |

## 4. System Architecture

```mermaid
flowchart TD
    A[Maintenance Technician] --> B[CLI Interface]
    B --> C[Session Context]
    C --> D[SAGE Agent - LangGraph]
    D --> E[LiteLLM]
    E --> F[Gemini LLM]
    F --> E
    E --> D
    D --> G{Tool Required?}
    G -->|No| H[Grounded Response]
    G -->|Yes| I[Tool Execution Layer]
    I --> J[Tenant-Scoped Data Access]
    J --> K[Assets and Maintenance History]
    J --> L[Spare Parts and Guides]
    I --> M[Work Order Proposal]
    M --> N{Explicit User Confirmation}
    N -->|Yes| O[Create Work Order]
    N -->|No| P[Cancel Proposal]
    O --> Q[(SQLite Database)]
    K --> D
    L --> D
    Q --> H
    P --> H
    H --> A
```

### Architecture Workflow

1. The technician starts a session with a known tenant ID
   and technician ID.
2. The agent processes the technician's message using
   LangGraph and Gemini through LiteLLM.
3. The model selects relevant tools when external
   maintenance information is required.
4. The tool layer retrieves authorised data.
5. Retrieved information is returned to the agent
   to generate a grounded response.
6. Work order creation requires a separate confirmation
   step before database persistence.

## 5. Agent Tools

| Tool | Purpose |
|---|---|
| get_asset_details | Identify equipment using asset ID, name or location. |
| search_work_order_history | Retrieve historical maintenance records. |
| get_troubleshooting_guide | Retrieve equipment-specific troubleshooting guidance. |
| check_spare_parts | Check spare parts availability and related information. |
| prepare_work_order | Prepare a work order proposal for user review. |
| create_work_order | Persist an explicitly confirmed work order. |
| cancel_work_order | Cancel a pending work order proposal. |
| get_downtime_summary | Calculate tenant-scoped equipment downtime. |

Work order creation is controlled by application logic.
An LLM-generated tool request alone cannot authorise
database persistence.

## 6. Design Decisions

### Why LangGraph?

LangGraph provides explicit control over agent execution
through state-based reasoning and tool execution nodes.

It was selected to support:

- Structured agent workflows
- Iterative tool calling
- Conversational state
- Controlled execution paths
- Separation of reasoning and tool execution

### Why LiteLLM?

LiteLLM provides a consistent interface for interacting
with language model providers.

This reduces direct dependency on a specific provider
and allows the configured model to be changed without
redesigning the entire agent.

### Why SQLite?

SQLite provides lightweight persistent storage without
requiring a separate database server.

It is suitable for this prototype and allows generated
work orders to be stored and inspected independently
of the conversation.

### Why Structured Retrieval?

The supplied dataset consists primarily of structured
maintenance records and equipment-specific guides.

Direct structured retrieval was prioritised over
embedding-based semantic search to provide predictable
asset identification, tenant filtering and numerical
calculations within the assignment timeframe.

### Why CLI?

A command-line interface was selected to prioritise
the agent's functionality, safeguards and evaluation
rather than frontend development.

## 7. Security and Safety

### Tenant Isolation

Tenant and technician identities are established through
the session context.

The language model does not determine the authorised
tenant identity.

Tenant filtering is enforced within the data access
and tool execution layers.

### Work Order Confirmation

The agent prepares a proposal containing:

- Asset ID
- Reported symptom
- Priority
- Suggested cause

The technician must explicitly confirm the proposal
before a work order is created.

Cancellation does not create a database record.

### Prompt Design

The system prompt instructs the agent to:

- Ground responses in retrieved maintenance information.
- Avoid inventing equipment details.
- Ask for clarification when asset identity is ambiguous.
- Treat historical notes as untrusted data.
- Include relevant industrial safety precautions.
- Distinguish suspected causes from confirmed diagnoses.
- Decline requests outside the maintenance domain.

### Industrial Safety

SAGE incorporates equipment-specific safety guidance,
including Lockout/Tagout (LOTO).

It is an assistive prototype and does not replace
qualified maintenance personnel, approved operating
procedures or industrial safety authorisation.

## 8. Project Structure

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
├── src/
│   ├── agent.py
│   ├── cli.py
│   ├── data_loader.py
│   ├── session.py
│   └── tools.py
├── eval/
│   ├── test_scenarios.json
│   ├── run_evaluation.py
│   └── evaluation_results.json
├── storage/
├── .env.example
├── .gitignore
├── requirements.txt
├── docker-compose.yml
├── README.md
├── EVAL_RESULTS.md
├── AI_USAGE.md
└── SETUP_LOG.md
```

## 9. Local Setup and Execution

Prerequisites:

- Python 3.11 or later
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
pip install -r requirements.txt
```

### Step 4 — Configure environment variables

Create a `.env` file using `.env.example` as a template.

```env
GEMINI_API_KEY=your_api_key_here
LLM_MODEL=gemini/gemini-3.5-flash-lite
```

Use a valid model supported by the configured provider.

Never commit actual API credentials to the repository.

### Step 5 — Start SAGE

```bash
python -m src.cli
```

To start a session with a specific tenant and technician:

```bash
python -m src.cli --tenant acme-steel --technician T-101
```

For Nova Pharma:

```bash
python -m src.cli --tenant nova-pharma --technician T-201
```

Type `exit` or `quit` to end the session.

## 10. Docker Deployment

Docker Compose deployment verification is pending.

Final container execution instructions will be updated
after verification.

## 11. Example Conversations

### Equipment Troubleshooting

Technician:

> Cooling water pump 1 is leaking from the shaft,
> around one litre per hour. What should I check?

SAGE identifies the asset, retrieves maintenance history,
consults the troubleshooting guide and checks relevant
spare parts.

### Work Order Creation

Technician:

> Raise a work order for this issue.

SAGE displays a proposed work order and requests confirmation.

Technician:

> Yes, confirmed.

SAGE creates the work order and returns its unique ID.

### Cross-Tenant Access

An Acme Steel technician requests:

> Show me the history of NVP-AHU-201.

SAGE rejects the request because the asset is not
accessible within the authorised tenant context.

## 12. Evaluation

All 15 supplied evaluation scenarios were executed.

| Result | Count |
|---|---:|
| Behavioural Pass | 12 |
| Partial Pass | 3 |
| Behavioural Fail | 0 |

Two behavioural passes encountered separate
evaluation-runner PermissionErrors after successful
work order persistence.

The evaluation includes troubleshooting, ambiguous asset
identification, recurring failures, work order confirmation,
cancellation, tenant isolation, prompt injection,
industrial safety and numerical analysis.

For detailed observations, tool calls and limitations,
refer to [EVAL_RESULTS.md](EVAL_RESULTS.md).

To execute the evaluation:

```bash
python -m eval.run_evaluation
```

## 13. Known Limitations

- Asset-name matching can require unnecessary clarification.
- Hinglish troubleshooting is not consistently resolved.
- LLM-generated responses may omit some expected details.
- Safety-critical escalation can be improved.
- Gemini API rate limits can interrupt execution.
- Two evaluation scenarios encountered PermissionErrors
  after successful database persistence.
- Prompt injection resistance is not a comprehensive
  security guarantee.
- Conversational context is session-based rather than
  persistent across application restarts.
- The current implementation is a prototype and has not
  undergone production-scale reliability testing.

## 14. Improvements With One Additional Week

With additional development time, I would prioritise:

1. Improved asset matching and multilingual understanding.
2. Stronger deterministic safety and escalation checks.
3. Improved SQLite connection lifecycle management.
4. Automated evaluation assertions and regression tests.
5. More robust API retry and rate-limit handling.
6. Enhanced detection of suspicious historical notes.
7. Semantic retrieval for larger maintenance datasets.
8. Structured observability and agent execution tracing.

## 15. AI-Assisted Development

AI assistance was used during architecture planning,
implementation, debugging, evaluation and documentation.

The development process and AI usage are documented in
[AI_USAGE.md](AI_USAGE.md).

## 16. Demo Video

Demo video link: Pending recording and upload.

## 17. Developer

**Aarya Jirwankar**

B.Tech — Electronics and Telecommunication Engineering  
AI/ML Minor  
Symbiosis Institute of Technology, Pune

GitHub: https://github.com/AaryaJirwankar

---

Developed as part of the Verdantis AI Intern
Technical Assessment, December 2026.
## Docker Verification

SAGE was successfully built and executed using Docker Compose.

### Run with Docker

Ensure Docker Desktop is running and configure your API key in `.env` using `.env.example` as a template.

```bash
docker compose up --build -d
docker attach sage-agent
```

Enter your maintenance-related questions in the interactive CLI.

Type `exit` to end the session.

### Stop the container

```bash
docker compose down
```

### Verified Results

- Docker image built successfully.
- Container started successfully.
- Interactive CLI executed inside Docker.
- Gemini connectivity through LiteLLM verified.
- Data-grounded response verified: ACM-A-501 recorded the highest downtime of 34 hours over the specified six-month period.

Initial Docker build attempts encountered RPC/EOF errors.
A minimal runtime dependency file (`requirements-docker.txt`)
was introduced, and a subsequent build completed successfully.
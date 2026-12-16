# SAGE — AI Usage Documentation

**Developer:** Aarya Jirwankar
**Project:** Semantic Agent for Grounded Execution (SAGE)
**Assignment:** Verdantis AI Intern Take-Home Assignment
**Date:** 15 December 2026

## 1. AI Tools Used

| Tool | Purpose |
|---|---|
| ChatGPT (OpenAI) | Assignment analysis, technical guidance, development planning, troubleshooting and documentation |
| Visual Studio Code | Primary development environment |

VS Code is listed as the development environment, not
as an AI assistant. GitHub Copilot and Windsurf have
not been used for implementation at this stage.

## 2. AI-Assisted Development Approach

ChatGPT is being used as a technical development
assistant throughout the project.

The development process follows an incremental workflow:

1. Understand the assignment requirements.
2. Discuss implementation options.
3. Review suggested commands and their purpose.
4. Execute commands in the local development environment.
5. Verify actual outputs.
6. Diagnose and resolve errors.
7. Document decisions and results.
8. Proceed to the next development step.

Commands are executed by the developer in VS Code.
Terminal outputs and screenshots are shared with
ChatGPT for verification and troubleshooting.

## 3. Initial AI Assistance

AI assistance has been used for:

- Understanding the Verdantis assignment requirements.
- Identifying mandatory deliverables and constraints.
- Discussing potential agent architecture and technologies.
- Selecting the project name and its acronym.
- Comparing VS Code and Windsurf.
- Git installation and configuration guidance.
- Resolving Git PATH configuration issues.
- Initializing the local Git repository.
- Creating and verifying .gitignore rules.
- Creating an isolated Python virtual environment.
- Resolving PowerShell execution policy restrictions.
- Selecting the project-specific Python interpreter.
- Drafting development setup documentation.

## 4. Main Prompts and Instructions

The following are representative prompts and
instructions from the development conversation.
Some are summarized for readability rather than
reproduced as verbatim transcripts.

### Prompt 01 — Assignment Analysis

Review the supplied assignment README and identify
the mandatory requirements, technical constraints,
repository structure, evaluation criteria and
submission deliverables.

### Prompt 02 — Project Naming

Suggest a meaningful project name that reflects
the actual functionality of the troubleshooting
agent and its technical architecture.

### Prompt 03 — Development Environment Selection

Compare VS Code and Windsurf for this project.
Explain which environment is appropriate given
the existing setup and submission deadline.

### Prompt 04 — Incremental Development

"Let's start one by one, one step at a time.
Do not rush, do not jump, do not ignore any minor step."

### Prompt 05 — Assignment Compliance

Follow the exact file names, folder structure
and technical guidelines specified in the original
assignment README.

### Prompt 06 — Development Documentation

Document the Git installation process, configuration
changes, encountered errors, troubleshooting steps
and development decisions in the repository.

### Prompt 07 — Error Resolution

Analyze terminal errors using the actual screenshots
and provide appropriate solutions without making
unnecessary permanent system configuration changes.

## 5. AI-Assisted Troubleshooting

| Issue | AI Assistance | Verification |
|---|---|---|
| Git command not recognized | Identified PATH configuration issue and suggested temporary and persistent user-level updates | Git version successfully returned after restarting VS Code |
| Terminal display glitch | Suggested reopening the integrated terminal | Readable output obtained |
| Virtual environment activation blocked | Identified PowerShell execution policy restriction and suggested process-scoped RemoteSigned policy | Virtual environment successfully activated |
| Python interpreter selection | Guided selection of the project-specific interpreter | Terminal interpreter path verified and editor selection confirmed by developer |

The terminal display issue occurred again later.
Its underlying cause has not been established.

Detailed troubleshooting commands and results
are maintained in SETUP_LOG.md.

## 6. Developer Responsibilities

The developer is responsible for:

- Reviewing AI-generated suggestions.
- Executing and verifying development commands.
- Understanding the project architecture.
- Reviewing generated source code.
- Testing functionality against assignment requirements.
- Protecting credentials and API keys.
- Reporting evaluation results accurately.
- Explaining implementation decisions during the interview.

AI-generated suggestions are not treated as
automatically correct or verified.

## 7. Security and Responsible AI Usage

- API keys must not be committed to GitHub.
- Sensitive environment files are excluded using
  .gitignore.
- The required .env.example will contain variable
  names and placeholders only.
- Assignment data and original filenames will be
  preserved.
- AI-generated implementation will be reviewed
  and tested before submission.
- Evaluation results will reflect actual observed
  behavior rather than assumed success.

## 8. Development Status

At this stage, AI assistance has primarily supported
planning, environment configuration, troubleshooting
and documentation.

The agent, tools, application interface and evaluation
pipeline have not yet been implemented or tested.

This document will be updated as development progresses,
including additional prompts, AI-generated code,
implementation decisions, corrections and test results.
---

## 9. Docker and WSL Troubleshooting

**Date:** 15 December 2026

### 9.1 AI Assistance

ChatGPT assisted with:

- Selecting the Windows AMD64 Docker installer.
- Configuring the WSL 2 backend.
- Identifying the disabled Virtual Machine Platform feature.
- Providing the Administrator PowerShell command required
  to enable the Windows feature.
- Diagnosing the Docker daemon connection error.
- Guiding Docker Engine initialization.
- Verifying container execution using hello-world.

### 9.2 Main Prompts and Technical Guidance

The primary queries and discussions involved:

- Selecting the appropriate Docker installation settings.
- Understanding Docker account registration.
- Resolving the Virtual Machine Platform error.
- Resolving the Docker daemon connection failure.
- Verifying Docker Engine and Docker Compose functionality.
- Understanding Docker's role in the assignment requirements.

### 9.3 Human Execution and Verification

The developer manually performed the installation,
system configuration, Windows restart and terminal
verification commands.

AI assistance was used for technical guidance,
troubleshooting and documentation.

### 9.4 Outcome

- Docker Desktop installation: Successful
- WSL 2 configuration: Successful
- Docker Compose verification: Successful
- Docker Engine initialization: Successful
- Hello-world container execution: Successful

### 9.5 Development Status

The development environment is operational.

The SAGE application, Dockerfile, Docker Compose
configuration and application-level testing have
not yet been completed.

**Status:** Environment setup and Docker verification
completed successfully.
## 10. GitHub Repository Setup and Publication

**Date:** 16 December 2026

### 10.1 AI Assistance

ChatGPT was used to assist with:

- GitHub repository configuration.
- Git staging and initial commit commands.
- Preliminary secret exposure checks.
- Remote repository configuration.
- Git Credential Manager authentication.
- Troubleshooting command syntax and authentication issues.
- Documentation of setup decisions and verification results.

### 10.2 Human Verification

All commands were executed manually by the developer.
Terminal outputs and GitHub repository contents were
reviewed to verify successful publication.

### 10.3 Outcome

The initial SAGE repository was successfully published
to GitHub, with the local main branch tracking origin/main.

Application implementation and evaluation remain pending.
## 11. Dependency Selection and Verification

**Date:** 16 December 2026

### 11.1 AI Assistance

ChatGPT assisted with:

- Selection of libraries for agent orchestration,
  LLM integration, data processing and the chat interface.
- Dependency installation commands.
- Dependency consistency verification.
- Creation of requirements.txt for reproducibility.

### 11.2 Human Verification

The developer manually executed the installation
and verification commands within the virtual environment.

The dependency consistency check returned:
"No broken requirements found."

The generated requirements.txt was verified.

### 11.3 Outcome

Local dependency installation and verification
completed successfully.

Docker compatibility and application-level
testing remain pending.
## 12. Data Access Layer and Session Management

**Date:** 16 December 2026

### 12.1 AI Assistance

ChatGPT assisted with:

- Data access layer architecture and code generation.
- CSV and JSON dataset loading using Pandas.
- Missing-value normalization.
- Code-level tenant filtering.
- Troubleshooting guide retrieval.
- Session management using immutable dataclasses.
- Technician membership validation.
- Generation of verification commands.

### 12.2 Main Prompts and Development Approach

The developer requested step-by-step assistance
for implementing the data access layer and
session management according to the assignment
requirements.

AI-generated code was manually added to the
project and tested through the VS Code terminal.

### 12.3 Human Verification

The developer executed and verified:

- Successful dataset loading.
- Acme Steel asset count: 12.
- Nova Pharma asset count: 9.
- Asset-level tenant isolation.
- Troubleshooting guide retrieval.
- Authorized technician session creation.
- Unauthorized session rejection.

### 12.4 Outcome

Both modules were implemented successfully
and passed initial verification.

Complete agent-level security testing and
tool integration remain pending.


## 13. Final Implementation and Evaluation Update

Date: 16 December 2026

Following the earlier development stages, the following
components were implemented and tested:

- LangGraph agent orchestration.
- Gemini integration through LiteLLM.
- Conversational CLI.
- Maintenance tool integration.
- Confirmation-controlled work order creation.
- Work order cancellation and SQLite persistence.
- Cross-tenant access prevention.
- Tenant-scoped downtime aggregation.
- Automated evaluation runner.

## 14. Evaluation and AI-Assisted Debugging

ChatGPT assisted with resolving model availability errors,
unsupported parameters, syntax errors, confirmation handling
and API rate-limit issues.

All 15 supplied evaluation scenarios were executed.

Manual behavioural assessment:

- Pass: 12
- Partial: 3
- Fail: 0

Two behavioural passes encountered separate evaluation-runner
PermissionErrors after successful work order persistence.

Detailed results and limitations are recorded in
EVAL_RESULTS.md.

## 15. Final Development Decision

Given the limited assignment timeframe, I decided to
prioritise a functional prototype, mandatory safeguards,
transparent evaluation and submission readiness rather
than additional features or prolonged debugging.

AI assistance contributed substantially to implementation,
debugging and documentation. I directed the development
process, integrated the generated code, executed tests
and reviewed the observed results.

The project is presented as an AI-assisted implementation
with documented limitations, not a production-ready system.

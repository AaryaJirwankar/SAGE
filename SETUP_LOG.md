# SAGE — Development Setup Log

**Project:** SAGE — Semantic Agent for Grounded Execution
**Developer:** Aarya Jirwankar
**Assignment:** Verdantis AI Intern Take-Home Assignment
**Development Start Date:** 15 December 2026
**Operating System:** Windows
**Development Environment:** Visual Studio Code

---

## 1. Purpose of This Document

This document maintains a chronological record of the development
environment setup, configuration decisions, technical issues,
troubleshooting procedures and verification results.

It supplements the required README.md and AI_USAGE.md files
without replacing any mandatory assignment documentation.

## 2. Development Environment Selection

Visual Studio Code was selected as the primary development
environment.

Windsurf was also considered because of its native agentic
coding capabilities and integrated AI-assisted workflows.

VS Code was selected for the following reasons:

- Familiarity with the development environment.
- Existing Python development configuration.
- Integrated PowerShell terminal.
- Git integration.
- Python debugging and extension support.
- Reduced environment setup overhead.
- Compatibility with the proposed project architecture.

This was a practical decision based on the assignment deadline
and existing development environment, not a comparative
performance benchmark.

## 3. Git Installation and Configuration

Git for Windows was installed for source code version control
and GitHub repository management.

### 3.1 Installation Configuration

The following installation options were selected:

| Configuration | Selected Option |
|---|---|
| Default editor | Visual Studio Code |
| SSH executable | Bundled OpenSSH |
| HTTPS transport backend | Windows Secure Channel |
| Line ending conversion | Windows checkout, Unix-style commits |
| Git Bash terminal emulator | MinTTY |
| Default git pull behavior | Merge |
| Credential helper | Git Credential Manager |
| File system caching | Enabled |
| Symbolic links | Disabled |

### 3.2 Git PATH Configuration Issue

After installation, Git was initially not recognized in the
VS Code PowerShell terminal.

The Git executable was verified directly using:

```powershell
& "C:\Program Files\Git\cmd\git.exe" --version
```

The successful execution confirmed that Git was installed
and that the issue was related to PATH configuration.

A temporary PATH update was applied:

```powershell
$env:Path += ";C:\Program Files\Git\cmd"
```

A persistent user-level PATH update was subsequently applied:

```powershell
$p = [Environment]::GetEnvironmentVariable("Path", "User")

if (($p -split ";") -notcontains "C:\Program Files\Git\cmd") {
    [Environment]::SetEnvironmentVariable(
        "Path",
        "$p;C:\Program Files\Git\cmd",
        "User"
    )
}
```

VS Code was restarted and Git was verified again.

```powershell
git --version
```

Verified output:

```text
git version 2.56.1.windows.2
```

Status: Resolved.

### 3.3 Git Identity Configuration

The developer's Git identity was configured globally.

```powershell
git config --global user.name "Aarya Jirwankar"
git config --global user.email "<developer-email>"
```

The email address is represented by a placeholder in this
document.

Configuration was verified using:

```powershell
git config --global --list
```

The developer name, email address and default editor
configuration were successfully verified.

## 4. Python and pip Verification

The existing Python installation was verified before
creating the project environment.

```powershell
python --version
pip --version
```

Verified versions:

| Component | Version |
|---|---|
| Python | 3.13.13 |
| pip | 26.0.1 |
| Git | 2.56.1.windows.2 |

Python 3.13 satisfies the assignment's Python 3.11+
requirement.

Compatibility with individual project dependencies will
be verified during dependency installation.

## 5. Project Naming

The project was named SAGE.

SAGE stands for Semantic Agent for Grounded Execution.

- Semantic: Understanding technician queries and their context.
- Agent: Reasoning and selecting appropriate tools.
- Grounded: Using supplied data and troubleshooting guides.
- Execution: Performing authorized actions with confirmation.

The name was also inspired by Sage, the X-Men character
associated with computer-like intelligence and analytical
capabilities.

The project name does not imply that embedding-based
semantic search has already been implemented.

## 6. Project Directory Creation

The project directory was created using PowerShell.

```powershell
cd "$HOME\Desktop"
mkdir SAGE
cd SAGE
code .
```

Project directory:

```text
%USERPROFILE%\Desktop\SAGE
```

The SAGE workspace was successfully opened in VS Code.

## 7. VS Code Workspace Trust

The newly created workspace initially opened in Restricted
Mode.

Workspace Trust was enabled specifically for the
self-created SAGE project directory.

This enabled normal development functionality, including
debugging, extensions and task execution.

VS Code's Workspace Trust security feature was not
disabled globally.

Status: Successfully verified.

## 8. Git Repository Initialization

A local Git repository was initialized using:

```powershell
git init -b main
```

Repository status was verified using:

```powershell
git status
```

Verified results:

- Repository successfully initialized.
- Initial branch: main.
- No existing commits.
- No existing tracked files.

The repository has not yet been published to GitHub.

## 9. Git Security Configuration

A .gitignore file was created before configuring
credentials or installing project dependencies.

```powershell
New-Item -ItemType File -Name ".gitignore"
```

Exclusion rules were added for:

- Environment variables and secrets.
- Python virtual environments.
- Python cache files.
- Testing cache.
- Runtime databases.
- Runtime logs.
- Local IDE configuration.
- Operating system files.

The required .env.example file was explicitly excluded
from the environment-file ignore rule so that it can
be committed to the repository.

### 9.1 Verification

```powershell
git check-ignore -v .env
git check-ignore -v .venv/test.py .env.example
```

Verified results:

| Path | Result |
|---|---|
| .env | Ignored |
| .venv/test.py | Ignored |
| .env.example | Not ignored |

Status: Passed.

These rules reduce accidental secret exposure but do not
replace reviewing staged files before committing.

### 9.2 Terminal Display Issue

During verification, the PowerShell terminal displayed
overlapping command text and prompts.

The affected terminal was closed and a new integrated
PowerShell terminal was opened.

The verification commands were executed again and
produced readable, correct results.

Status: Resolved.

## 10. Python Virtual Environment

An isolated Python virtual environment was created.

```powershell
python -m venv .venv
```

Purpose:

- Isolate project dependencies.
- Avoid conflicts with globally installed packages.
- Maintain a reproducible development environment.

### 10.1 Activation Attempt

```powershell
.\.venv\Scripts\Activate.ps1
```

The initial activation attempt failed.

Reported errors:

```text
PSSecurityException
UnauthorizedAccess
Running scripts is disabled on this system.
```

The issue was identified as a PowerShell execution
policy restriction rather than a Python installation
failure.

### 10.2 Execution Policy Resolution

A temporary process-level execution policy was applied.

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

The Process scope was selected to avoid permanently
changing the system-wide execution policy.

The activation command was executed again:

```powershell
.\.venv\Scripts\Activate.ps1
```

The virtual environment was successfully activated,
as indicated by the (.venv) terminal prefix.

Status: Resolved.

Note: The temporary execution policy applies only to
the current PowerShell process.

### 10.3 Python Interpreter Verification

```powershell
python -c "import sys; print(sys.executable)"
```

The returned interpreter path pointed to:

```text
SAGE\.venv\Scripts\python.exe
```

This confirmed that Python was executing from the
project-specific virtual environment.

### 10.4 VS Code Interpreter Selection

The VS Code Command Palette was opened and the
following command was selected:

```text
Python: Select Interpreter
```

The project-specific .venv interpreter was selected.

Selection was confirmed by the developer.

## 11. Assignment Structure Compliance

The original Verdantis assignment README is treated
as the primary source of project requirements.

The required submission structure includes:

```text
SAGE/
├── README.md
├── EVAL_RESULTS.md
├── AI_USAGE.md
├── docker-compose.yml
├── .env.example
├── src/
└── eval/
```

The supplied datasets and troubleshooting guides will
retain their original names and organization.

Additional supporting files will not replace or rename
mandatory submission files.

## 12. Current Development Status

| Task | Status |
|---|---|
| Git installation | Completed |
| Git PATH configuration | Completed |
| Git identity configuration | Completed |
| Python and pip verification | Completed |
| Project directory creation | Completed |
| VS Code workspace configuration | Completed |
| Git repository initialization | Completed |
| .gitignore configuration | Completed |
| .gitignore verification | Completed |
| Virtual environment creation | Completed |
| Virtual environment activation | Completed |
| Python interpreter verification | Completed |
| VS Code interpreter selection | Completed |
| Assignment data import | Completed - filenames verified |
| Dependency installation | Pending |
| WSL installation | Completed |
| Virtual Machine Platform configuration | Completed |
| Docker Desktop installation | Completed |
| Docker Engine verification | Completed |
| Docker Compose installation | Completed |
| Docker container execution | Verified |
| Agent implementation | Pending |
| Tool implementation | Pending |
| SAGE Docker configuration | Pending |
| Evaluation scenarios | Pending |
| GitHub publication | Completed |
| Demonstration video | Pending |

---

This document will be updated throughout development
to record subsequent implementation decisions,
technical issues and verification results.
---

## 13. Docker Desktop and WSL 2 Configuration

**Date:** 15 December 2026

### 13.1 Installed Components

- Docker Desktop: 4.103.0
- Docker Engine: 29.10.2
- Docker Compose: v5.8.1
- WSL: 3.0.5.0
- Architecture: AMD64
- Backend: WSL 2
- Installation mode: Per-user installation
- Docker account: Personal account

### 13.2 Installation and Configuration

Docker Desktop was installed using the Windows AMD64
installer downloaded from the official Docker website.

The WSL 2 backend was selected to support Linux-based
container execution on Windows.

### 13.3 Technical Issues and Resolution

Docker Desktop initially failed to start because the
Windows Virtual Machine Platform feature was not enabled.

The following command was executed in Administrator
PowerShell:

`Enable-WindowsOptionalFeature -Online -FeatureName VirtualMachinePlatform`

The system was restarted to apply the configuration.

During initial verification, the Docker client failed
to connect to the Docker daemon because the Docker
Engine was not running.

Docker Desktop was launched again, and the WSL backend
was allowed to initialize successfully.

The Docker Engine subsequently displayed the
"Engine running" status.

### 13.4 Verification Commands

The following commands were executed during setup
and verification:

- `wsl --version`
- `docker --version`
- `docker compose version`
- `docker info`
- `docker run --rm hello-world`

### 13.5 Verification Results

- WSL installation: Successful
- Docker Desktop installation: Successful
- Docker CLI verification: Successful
- Docker Compose verification: Successful
- Docker Engine initialization: Successful
- Docker Hub image download: Successful
- Container creation and execution: Successful

The hello-world container was successfully downloaded
and executed, confirming that the Docker environment
is operational.

### 13.6 Relevance to SAGE

Docker will provide a reproducible and portable
execution environment for the SAGE application.

Docker Compose will be used to satisfy the assignment
requirement of launching the application using:

`docker compose up`

Environment variables and API credentials will be
managed through a local `.env` file, while
`.env.example` will contain variable names and
placeholders without exposing actual credentials.

### 13.7 Current Status

Docker and WSL environment setup: COMPLETED.

Docker container execution: VERIFIED.

SAGE-specific Dockerfile, Docker Compose configuration,
application integration and end-to-end container
testing: PENDING.
## 14. GitHub Repository Configuration and Initial Publication

**Date:** 16 December 2026

### 14.1 Repository Configuration

- Repository name: SAGE
- Repository owner: AaryaJirwankar
- Visibility: Public
- Default branch: main
- Existing local Git repository connected to GitHub.
- README and .gitignore maintained locally to avoid
  conflicting repository initialization.

### 14.2 Initial Publication

- Reviewed staged files before committing.
- Verified exclusion of .env and .venv.
- Performed a preliminary secret keyword check.
- Created the initial Git commit.
- Configured the GitHub remote origin.
- Authenticated using Git Credential Manager.
- Pushed the initial project structure, assignment
  dataset and documentation to GitHub.

### 14.3 Challenges and Resolution

- An unnecessary screenshot file (image.png) was
  removed before committing.
- Git displayed LF-to-CRLF line-ending warnings.
  These did not prevent staging or committing.
- A duplicated remote configuration command caused
  a syntax error, resolved by correcting the command.
- Browser authentication temporarily interrupted
  the push. Authentication and publication were
  subsequently completed successfully.

### 14.4 Verification

- Remote fetch and push URLs verified.
- Initial GitHub push completed successfully.
- Local main branch tracks origin/main.
- Git confirmed "Everything up-to-date".
- Repository files verified through the GitHub interface.

Repository:
https://github.com/AaryaJirwankar/SAGE

### 14.5 Status

Initial repository publication: Completed.

Application implementation, dependency installation,
application-level Docker configuration, evaluation
and demonstration video remain pending.
## 15. Dependency Installation and Verification

**Date:** 16 December 2026

### 15.1 Core Dependencies

- LangGraph 1.3.3
- LangChain Core 1.9.5
- LiteLLM 1.113.5
- Streamlit 1.68.0
- Pandas 3.1.2
- Python-dotenv 1.2.4
- Pydantic 2.14.4

### 15.2 Verification

All dependencies were installed within the project's
isolated Python virtual environment.

Command executed:

    python -m pip check

Result: No broken requirements found.

### 15.3 Dependency Management

Created requirements.txt using pip freeze to record
exact installed package versions and support
reproducible installation.

### 15.4 Current Status

- Dependency installation: COMPLETED.
- Dependency consistency check: PASSED.
- requirements.txt creation: VERIFIED.
- Docker dependency compatibility: PENDING.
- Application implementation: PENDING.
## 16. Data Access Layer and Session Management

**Date:** 16 December 2026

### 16.1 Data Access Layer

Created `src/data_loader.py` to handle:

- CSV and JSON dataset loading.
- Missing-value normalization.
- Tenant-specific data filtering.
- Invalid tenant ID rejection.
- Troubleshooting guide retrieval.
- Shared failure-code access.

Pandas was selected for structured data retrieval.
An explicit filename mapping was used for guide access.

### 16.2 Session Management

Created `src/session.py` to handle:

- Technician identity validation.
- Tenant membership verification.
- Unique session ID generation using UUID.
- Immutable session context using a frozen dataclass.
- Rejection of unauthorized technician-tenant combinations.

### 16.3 Verification Results

| Test | Result |
|---|---|
| Dataset loading | PASSED |
| Acme Steel asset count (12) | PASSED |
| Nova Pharma asset count (9) | PASSED |
| Asset-level tenant isolation | PASSED |
| Centrifugal pump guide retrieval | PASSED |
| Authorized session creation | PASSED |
| Unauthorized session creation | PASSED |

### 16.4 Security Verification

Technician T-101 was successfully assigned to
the acme-steel tenant.

An attempt to create a session for T-101 under
nova-pharma was rejected with PermissionError.

### 16.5 Current Status

Data access and session management implemented
and initial verification completed.

Agent tool integration and end-to-end tenant
isolation testing remain pending.
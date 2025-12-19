# AI Agent Pentesting Framework – Automated Edition

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/Framework-Flask-green.svg)](https://flask.palletsprojects.com/)

**Author:** IMApurbo  
**Version:** 1.0  
**Release Date:** December 2025  

---

## Overview

**AI Agent Pentesting Framework – Automated Edition** is a fully automated, AI-driven web application security testing platform designed for bug bounty hunters, security researchers, and red-team professionals.

The framework orchestrates multiple intelligent agents to perform reconnaissance, crawling, vulnerability classification, payload generation, exploitation attempts, and verification—delivering actionable findings through a modern web interface.

The system prioritizes **accuracy, safety, reproducibility, and authorized testing**.

---

## Key Capabilities

### Automated Reconnaissance
- Subdomain enumeration using `subfinder` and `gobuster`
- Live host discovery via `httpx`
- DNS and HTTP/HTTPS reachability validation

### Intelligent Crawling
- Deep endpoint discovery using **CrawlerX**
- Automatic endpoint normalization and deduplication

### AI-Driven Security Analysis
Powered by AI agents using **GPT-4o-mini** via :contentReference[oaicite:0]{index=0} API:

- **Planner Agent** – Builds a structured attack strategy
- **Classification Agent** – Maps endpoints to likely vulnerability classes
- **Exploit Agent** – Generates and executes context-aware payloads
- **Verification Agent** – Confirms true positives with evidence

### Web-Based Interface
- Real-time execution and AI reasoning logs
- Live vulnerability findings panel
- Scan progress tracking
- One-click Markdown report generation

### Safety Controls
- Non-destructive payloads
- Limited testing scope for controlled execution
- Manual scan termination at any time

---

## Architecture Overview

```

User Input
↓
Reconnaissance
↓
CrawlerX Endpoint Discovery
↓
AI Planning & Classification
↓
Payload Generation & Testing
↓
Verification & Reporting

````

---

## Installation

### System Requirements

- Linux or macOS
- Python 3.8 or higher
- Go (for reconnaissance utilities)
- Internet access for AI API integration

---

### Step 1: Install External Reconnaissance Tools

```bash
go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
go install github.com/projectdiscovery/httpx/cmd/httpx@latest
````

Install `gobuster` using your system package manager:

```bash
# Debian / Ubuntu
sudo apt install gobuster

# macOS
brew install gobuster
```

---

### Step 2: Create Dedicated Virtual Environment for CrawlerX

The framework **requires CrawlerX to be installed in a fixed location**:

```
~/myenv/bin/crawlerx
```

Create a Python virtual environment in your home directory:

```bash
cd ~
python3 -m venv myenv
source ~/myenv/bin/activate
```

Install **CrawlerX** inside this environment:

```bash
pip install crawlerx
```

Verify installation:

```bash
which crawlerx
# Expected output:
# /home/<user>/myenv/bin/crawlerx
```

> ⚠ **Important**
> Do **not** install CrawlerX system-wide.
> The framework executes CrawlerX using its absolute path and expects it at `~/myenv/bin/crawlerx`.

---

### Step 3: Install the Framework

```bash
git clone https://github.com/IMApurbo/ai-agent-pentest-auto.git
cd ai-agent-pentest-auto
```

Create the prompts directory:

```bash
mkdir prompts
```

---

### Step 4: Run the Application

```bash
python3 app.py
```

Access the web interface:

```
http://localhost:5000
```

---

## Authentication

The framework uses the **Puter AI API** for AI agent intelligence.

1. Register or log in at [https://puter.com](https://puter.com)
2. Generate an API token
3. Paste the token into the web interface and save

> The token is stored locally in `auth_token.txt` (excluded from version control).

---

## Directory Structure

```
.
├── app.py                  # Application entry point
├── auth_token.txt          # API token (gitignored)
├── prompts/                # Vulnerability prompt templates
├── bounty_workspace/
│   ├── recon/              # Reconnaissance output
│   ├── scans/              # CrawlerX results
│   ├── endpoints/          # Parsed endpoints
│   ├── vulnerabilities/   # Verified findings
│   └── reports/            # Generated reports
└── README.md
```

---

## Usage Workflow

1. Enter a target domain (e.g., `example.com`)
2. Click **Start Auto Scan**
3. Monitor real-time execution and AI decisions
4. Download the final Markdown report upon completion

---

## Customization

* Add new vulnerability types by creating `.txt` prompt files in `prompts/`
* Modify scan limits and logic in `AgentOrchestrator.run()`
* Extend or replace AI agents with custom logic

---

## Dependencies

### Python Libraries

* Flask
* `requests`
* Standard Python libraries

### External Tools

* `subfinder`
* `httpx`
* `gobuster`
* `crawlerx`

---

## Runtime Assumptions

* CrawlerX binary path: `~/myenv/bin/crawlerx`
* Virtual environment activation is **not required at runtime**
* The framework executes CrawlerX via absolute path

---

## Legal Notice

⚠ **Authorized Use Only**

This tool is intended strictly for:

* Systems you own
* Systems for which you have explicit written authorization

Unauthorized testing is illegal and unethical.

---

## License

This project is licensed under the MIT License.
See the `LICENSE` file for details.

---

## Disclaimer

This software is provided **“as is”**, without warranty of any kind.
The author assumes no responsibility for misuse, damage, or legal consequences arising from improper use.

---

**Ethical Hacking First. Always.**
— IMApurbo


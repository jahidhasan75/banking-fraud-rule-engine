# Banking Fraud Rule Engine

## Overview

The **Banking Fraud Rule Engine** is a FastAPI-based backend service designed to evaluate banking transactions against configurable fraud detection rules. This repository currently provides the initial project structure and foundational API entry point with a health check endpoint.

## Technology Stack

- **Language:** Python 3.10+
- **Web Framework:** FastAPI (`0.115.0`)
- **ASGI Server:** Uvicorn (`0.30.6`)
- **Data Validation:** Pydantic (`2.9.2`)

## Project Structure

```text
banking-fraud-rule-engine/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jahidhasan75/banking-fraud-rule-engine.git
cd banking-fraud-rule-engine
```

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the local development server with auto-reload enabled:

```bash
uvicorn main:app --reload
```

Once running, the service is available at:

- **Health Check:** `http://127.0.0.1:8000/health`
- **Swagger UI (Interactive Docs):** `http://127.0.0.1:8000/docs`
- **ReDoc Documentation:** `http://127.0.0.1:8000/redoc`

## Local Development

- Ensure your virtual environment is activated before installing packages or running the server.
- Keep environment-specific secrets in a `.env` file (ignored by Git via `.gitignore`).
- Use `--reload` only during local development so code changes are automatically picked up by Uvicorn.

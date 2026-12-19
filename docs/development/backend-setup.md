# Backend Development Setup

This guide explains how to configure, run, and test the SHADOW AI backend in a local development environment.

## 1. Prerequisites

The following tools are required:

- Python 3.14
- Git
- A code editor (VS Code recommended)
- Command Prompt (CMD) or another compatible terminal

Verify the Python installation:

```cmd
python --version
```

Expected version:

```text
Python 3.14.x
```

## 2. Navigate to the Backend

From the repository root:

```cmd
cd backend
```

## 3. Create a Virtual Environment

Create an isolated Python environment:

```cmd
python -m venv .venv
```

Activate the environment:

```cmd
.venv\Scripts\activate
```

Verify the active interpreter:

```cmd
python --version
where python
```

The Python executable should resolve to the backend `.venv` directory.

## 4. Install Dependencies

Upgrade pip:

```cmd
python -m pip install --upgrade pip
```

Install project dependencies:

```cmd
python -m pip install -r requirements.txt
```

Verify dependency consistency:

```cmd
python -m pip check
```

## 5. Configure Environment Variables

Create a local `.env` file using the committed example:

```cmd
copy .env.example .env
```

The initial configuration includes:

```env
APP_NAME=SHADOW AI API
APP_VERSION=0.1.0
ENVIRONMENT=development
LOG_LEVEL=INFO
```

The `.env` file is intended for local configuration and should not be committed to Git.

## 6. Run the Backend

From the `backend` directory, with the virtual environment activated:

```cmd
uvicorn app.main:app --reload
```

The development server will be available at:

```text
http://127.0.0.1:8000
```

The `--reload` option automatically restarts the server when source files change.

## 7. Available API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Root welcome endpoint |
| GET | `/api/v1/health` | Backend health check |

### Interactive API Documentation

FastAPI provides automatically generated API documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## 8. Run Tests

From the `backend` directory:

```cmd
python -m pytest -v
```

The test suite currently covers:

- Root endpoint behavior
- Health endpoint behavior
- Unexpected exception handling

## 9. Run Code Quality Checks

### Ruff linting

```cmd
python -m ruff check .
```

### Ruff formatting verification

```cmd
python -m ruff format --check .
```

To automatically format files when needed:

```cmd
python -m ruff format .
```

## 10. Stop the Development Server

Press:

```text
CTRL + C
```

To deactivate the virtual environment:

```cmd
deactivate
```

## 11. Troubleshooting

### Python is not recognized

Verify the Python installation and ensure its executable is available through the system PATH.

### Virtual environment activation fails

Use Command Prompt and run:

```cmd
.venv\Scripts\activate.bat
```

### Dependencies are missing

Ensure the virtual environment is activated, then run:

```cmd
python -m pip install -r requirements.txt
```

### Port 8000 is already in use

Stop the existing process using the port or run the application on another port:

```cmd
uvicorn app.main:app --reload --port 8001
```

## 12. Current Implementation Scope

The current backend provides:

- FastAPI application initialization
- Centralized application settings
- Logging configuration
- Application lifespan management
- Root and health endpoints
- Centralized unexpected exception handling
- Automated tests and code quality checks

Database integration, document ingestion, retrieval pipelines, LLM orchestration, and agentic workflows are planned for subsequent development phases.

---

**Project:** SHADOW AI
**Document:** Backend Development Setup
**Status:** Initial backend foundation
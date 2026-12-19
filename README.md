# SHADOW AI

### Enterprise Knowledge & Intelligence Platform

SHADOW AI is an enterprise-oriented knowledge intelligence platform designed to transform unstructured organizational documents into accessible, searchable, and actionable knowledge.

The platform aims to combine advanced Retrieval-Augmented Generation (RAG), agentic AI workflows, document intelligence, and enterprise-grade software engineering.

## Vision

Build a reliable, secure, and evaluation-driven AI platform that enables organizations to interact intelligently with their internal knowledge.

## Core Capabilities

The planned platform capabilities include:

- Enterprise document ingestion and processing
- Dense, sparse, and hybrid information retrieval
- Advanced RAG and corrective retrieval
- LangGraph-based agentic workflows
- Evidence-grounded responses with citations
- Document-level access control
- Retrieval and generation evaluation
- Observability and performance monitoring

## Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI Orchestration | LangChain, LangGraph |
| Relational Database | PostgreSQL |
| Vector Database | Qdrant |
| Frontend | Next.js, Tailwind CSS |
| Infrastructure | Docker, Docker Compose |
| Testing | Pytest |
| Evaluation | RAGAS, Custom Evaluators |
| Observability | LangSmith, OpenTelemetry |
| CI/CD | GitHub Actions |

## Project Structure

```text
SHADOW-AI/
├── backend/
├── frontend/
├── docs/
│   ├── architecture/
│   ├── decisions/
│   └── development/
├── tests/
├── scripts/
├── .github/
│   └── workflows/
├── .gitignore
└── README.md
```

## Development

### Backend Setup

See the [Backend Development Setup Guide](docs/development/backend-setup.md) for instructions on:

- Configuring the Python environment
- Installing dependencies
- Running the FastAPI application
- Exploring API endpoints
- Running tests and code quality checks

### Continuous Integration

See the [CI Workflow Documentation](docs/development/ci-workflow.md) for details about:

- GitHub Actions workflow triggers
- Automated dependency installation
- Ruff linting and formatting
- Pytest execution
- CI pipeline behavior

### API Documentation

When the backend development server is running:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Development Philosophy

- Understand before implementing.
- Prefer simplicity over unnecessary abstraction.
- Measure system performance rather than assuming improvements.
- Treat testing as part of development.
- Maintain architectural discipline.
- Document significant engineering decisions.

## Project Status

SHADOW AI is currently in its foundation and project initialization phase.

The initial FastAPI backend foundation, automated backend CI workflow, and development documentation have been established.

Advanced RAG, document ingestion, database integration, agentic workflows, and frontend functionality remain part of the planned development roadmap.

## License

To be determined.
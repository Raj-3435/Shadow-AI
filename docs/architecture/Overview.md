# SHADOW AI — Architecture Overview

## 1. Architectural Vision

SHADOW AI follows a modular architecture that separates application interfaces, business logic, retrieval infrastructure, AI orchestration, and persistence.

The platform is being developed incrementally, with each capability introduced only after its architectural and engineering foundations are established.

## 2. Logical Components

### Application Layer

Responsible for user-facing APIs and frontend interactions.

### Document Intelligence Layer

Responsible for document ingestion, extraction, normalization, chunking, and indexing.

### Retrieval Layer

Responsible for dense retrieval, sparse retrieval, hybrid search, reranking, and evidence selection.

### Intelligence Layer

Responsible for query processing, answer generation, verification, and agentic orchestration.

### Persistence Layer

Responsible for relational data, vector storage, and application state.

### Evaluation and Observability Layer

Responsible for quality measurement, tracing, latency monitoring, and system reliability.

## 3. Technology Direction

- FastAPI for backend services.
- PostgreSQL for relational persistence.
- SQLAlchemy 2.x for relational data access.
- asyncpg for asynchronous PostgreSQL connectivity.
- Alembic for database schema migrations.
- Qdrant for vector retrieval.
- LangChain and LangGraph for AI workflows.
- Next.js for the frontend.
- Docker for reproducible environments.
- pytest for automated testing.
- RAGAS and custom evaluators for retrieval and generation evaluation.
- LangSmith and OpenTelemetry for observability.

These technologies represent the agreed direction. Their inclusion does not imply that every component has already been implemented.

## 4. Architectural Principles

1. Separation of concerns.
2. Loose coupling between modules.
3. Explicit interfaces and contracts.
4. Testability.
5. Secure-by-design development.
6. Measurable system quality.
7. Incremental architectural evolution.
8. Evidence-based architectural decisions.
9. Controlled complexity and scope.

## 5. Current Implementation Status

### Implemented

The initial backend engineering foundation includes:

- FastAPI application initialization.
- Centralized application settings using Pydantic Settings.
- Logging configuration.
- Application lifespan management.
- Root and health endpoints.
- Centralized unexpected exception handling.
- Automated backend tests.
- Ruff linting and formatting checks.
- GitHub Actions backend CI workflow.
- Initial development and architecture documentation.

### Planned — Next Phase

- PostgreSQL integration.
- SQLAlchemy asynchronous engine and session management.
- Alembic database migrations.
- Database connectivity and readiness checks.
- Database integration tests.

### Not Yet Implemented

- Document ingestion and processing.
- Qdrant integration and vector retrieval.
- Baseline and advanced RAG workflows.
- LangGraph orchestration and agentic workflows.
- Frontend application.
- Evaluation and observability integrations.
- Production deployment infrastructure.

## 6. Architecture Evolution

The architecture will evolve through documented decisions and incremental implementation.

Each major architectural change should be supported by an Architecture Decision Record (ADR), appropriate tests, and updated documentation.

The current implementation status should be updated as capabilities are completed.
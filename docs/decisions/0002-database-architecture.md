# ADR 0002: Adopt PostgreSQL with Asynchronous SQLAlchemy

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decision Area:** Backend Persistence Architecture

## 1. Context

SHADOW AI requires a reliable persistence layer to support its future enterprise knowledge and intelligence capabilities.

The platform is expected to manage structured application data, users, document metadata, processing states, and other relational information.

The existing backend is built using FastAPI and asynchronous request handlers. Its application lifecycle is also asynchronous.

The database architecture must therefore integrate naturally with the existing backend while supporting maintainability, testability, concurrency, and future scalability.

## 2. Decision

Adopt the following database technology stack:

- **Database:** PostgreSQL
- **ORM:** SQLAlchemy 2.x
- **Database driver:** asyncpg
- **Database interaction:** Asynchronous
- **Session management:** SQLAlchemy AsyncSession
- **Migration management:** Alembic
- **Configuration:** Environment-based configuration
- **Engine lifecycle:** Managed through FastAPI application lifespan

## 3. Architectural Design

### 3.1 Database Engine

A single SQLAlchemy asynchronous engine will be created for the application lifecycle.

The engine will manage database connections through its connection pool.

It will be disposed of during application shutdown.

### 3.2 Session Management

An asynchronous session factory will create database sessions.

Each API request requiring database access will receive its own AsyncSession through a FastAPI dependency.

Sessions will not be shared across concurrent requests.

Database transactions will be managed explicitly, with appropriate commit and rollback behavior.

### 3.3 Configuration

Database connection details will be provided through environment variables.

Credentials must never be committed to version control.

The application must support separate configurations for development, testing, and production environments.

### 3.4 Database Migrations

Alembic will manage database schema evolution.

All schema changes will be represented through version-controlled migration files.

Production schema management must not depend on automatic table creation during application startup.

### 3.5 Application Lifecycle

Database infrastructure will integrate with the existing FastAPI lifespan mechanism.

The application will initialize database resources during startup and release them during shutdown.

Database connectivity checks will be introduced as part of the readiness mechanism when database integration is implemented.

## 4. Alternatives Considered

### 4.1 Synchronous SQLAlchemy

Advantages:
- Simpler programming model.
- Mature ecosystem.
- Suitable for conventional synchronous applications.

Disadvantages:
- Requires careful handling within an asynchronous FastAPI application.
- Blocking database operations must not execute directly on the event loop.

Reason for rejection:

The existing backend already uses asynchronous endpoints and lifecycle management. An asynchronous database stack provides a consistent execution model.

### 4.2 SQLModel

Advantages:
- Integrates SQLAlchemy with Pydantic-style models.
- Reduces some model-definition duplication.

Disadvantages:
- Adds another abstraction over SQLAlchemy.
- Provides less direct exposure to SQLAlchemy's underlying concepts.

Reason for rejection:

Direct SQLAlchemy 2.x adoption provides greater architectural control and deeper understanding of the ORM and database layer.

### 4.3 Other Relational Databases

Other relational databases were considered unnecessary for the current project requirements.

PostgreSQL provides the required relational capabilities and a strong ecosystem for future enterprise application development.

## 5. Consequences

### Positive Consequences

- Consistent asynchronous architecture.
- Mature relational persistence.
- Explicit connection and session lifecycle management.
- Version-controlled schema migrations.
- Clear separation between API and persistence responsibilities.
- Foundation for future document and knowledge-management functionality.

### Trade-offs

- More complex setup than a synchronous database integration.
- Requires understanding asynchronous sessions and transaction boundaries.
- Requires database infrastructure for integration testing.
- Async database code must be designed carefully to avoid session misuse and concurrency problems.

## 6. Initial Backend Structure

The database implementation is expected to follow this structure:

```text
backend/
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── engine.py
│   │   └── session.py
│   ├── models/
│   │   └── __init__.py
│   ├── repositories/
│   └── main.py
├── alembic/
├── tests/
├── alembic.ini
└── requirements.txt
```

The structure may evolve as domain requirements become clearer.

## 7. Explicitly Deferred Decisions

The following components are outside the scope of this ADR:

- Qdrant integration.
- Redis.
- Background task processing.
- Multi-tenant database architecture.
- Document and chunk schema design.
- Embedding persistence.
- Agent orchestration.
- Frontend integration.

These decisions will be addressed in their respective implementation phases.

## 8. Development and Testing Strategy

PostgreSQL will be used as the relational database in development and production.

Docker Compose is the preferred approach for reproducible local database infrastructure, subject to the availability of Docker in the development environment.

Database integration tests will use PostgreSQL rather than relying exclusively on SQLite substitutes.

The CI pipeline will introduce a PostgreSQL service when database integration tests are implemented.

## 9. Security and Reliability Considerations

- Database credentials must be supplied through environment configuration.
- Database sessions must be properly closed.
- Failed transactions must be rolled back.
- Database exceptions must not expose credentials or internal connection details through API responses.
- Connection pool configuration must be explicit and appropriate for the deployment environment.
- Migrations must be reviewed and version controlled.

## 10. Review Conditions

This decision should be revisited if:

- The application's concurrency requirements materially change.
- Database workload characteristics require a different access strategy.
- Operational requirements justify a different persistence architecture.
- New requirements demand a different relational database technology.

---

**Decision:** Accepted.

**Project:** SHADOW AI — Enterprise Knowledge & Intelligence Platform

# ADR 0001: Adopt a Monorepo Structure

- Status: Accepted
- Date: 2026-12-18

## Context

SHADOW AI consists of multiple closely related components, including a Python backend, a Next.js frontend, shared documentation, and automated testing.

These components will evolve together and require coordinated development.

## Decision

Use a single Git repository containing the backend, frontend, documentation, tests, scripts, and CI/CD configuration.

## Alternatives Considered

### Multiple Repositories

Separate repositories for the backend, frontend, and infrastructure.

Advantages:
- Independent release cycles.
- Separate repository permissions.

Disadvantages:
- Increased coordination overhead.
- More complicated cross-component changes.
- Distributed project documentation.

## Consequences

Positive:
- Centralized project management.
- Easier cross-component development.
- Unified issue tracking and CI/CD.

Trade-offs:
- Repository complexity may increase as the application grows.
- CI workflows may eventually require path-based execution.

## Review Conditions

Reconsider this decision if independent deployment, ownership, or access-control requirements justify repository separation.

# Continuous Integration Workflow

This document describes the automated Continuous Integration (CI) workflow configured for SHADOW AI.

## 1. Overview

SHADOW AI uses GitHub Actions to automatically validate backend code whenever changes are pushed or a pull request is opened against the main branch.

The objective is to catch common issues early and maintain consistent code quality.

## 2. Workflow Location

The CI configuration is maintained at:

```text
.github/workflows/backend-ci.yml
```

## 3. Workflow Triggers

The workflow runs on:

- **Push:** Whenever code is pushed to any branch.
- **Pull Request:** Whenever a pull request targets the `main` branch.

This ensures that both individual development changes and proposed merges are automatically checked.

## 4. Execution Environment

The workflow runs on:

- Operating system: Ubuntu Latest
- Python version: 3.14
- Dependency manager: pip
- Automation platform: GitHub Actions

The CI environment is isolated from the developer's local machine.

## 5. Pipeline Execution

The workflow executes the following stages in sequence.

### Stage 1: Repository Checkout

Uses the GitHub Actions checkout action to retrieve repository contents.

### Stage 2: Python Environment Setup

Configures Python 3.14 using the official Python setup action.

Pip dependency caching is enabled to reduce installation time.

### Stage 3: Dependency Installation

Installs the backend dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Stage 4: Ruff Linting

Checks the backend code for configured linting violations:

```bash
python -m ruff check .
```

### Stage 5: Formatting Verification

Verifies that the code follows the configured Ruff formatting rules:

```bash
python -m ruff format --check .
```

This stage checks formatting without modifying source files.

### Stage 6: Automated Testing

Executes the backend test suite:

```bash
python -m pytest -v
```

The pipeline fails if any test fails or a preceding quality check returns an error.

## 6. Working Directory

The workflow uses the `backend` directory as the default working directory for execution commands.

This ensures that dependency installation, linting, formatting, and testing operate against the backend project.

## 7. Permissions

The workflow uses restricted repository permissions:

```yaml
permissions:
  contents: read
```

This follows the principle of least privilege for the current CI requirements.

## 8. Successful Execution

A successful pipeline indicates that:

- Dependencies were installed successfully.
- Ruff lint checks passed.
- Formatting verification passed.
- Automated tests passed.

A failed pipeline must be investigated and resolved before merging the associated pull request.

## 9. Current Limitations

The current CI pipeline validates the backend foundation only.

The following capabilities are not yet included:

- Frontend linting and build verification.
- Database integration testing.
- Docker image building.
- Security and dependency vulnerability scanning.
- Deployment automation.
- End-to-end testing.

These checks can be introduced when their corresponding components become part of the project.

## 10. Maintenance

When dependencies or backend quality checks change:

1. Update the relevant configuration.
2. Update `backend/requirements.txt` when dependencies change.
3. Verify checks locally.
4. Update this documentation if pipeline behavior changes.
5. Submit changes through a feature branch and pull request.

---

**Project:** SHADOW AI
**Document:** Continuous Integration Workflow
**Status:** Initial backend CI implementation
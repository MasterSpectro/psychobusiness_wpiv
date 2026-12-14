# Psychobusiness Research Architecture

This directory contains the first version of the scientific governance and agent specifications.

## Contents

- `FOUNDATION_V1.md`: foundational scientific framework.
- `agents/AGENT_ARCHITECTURE_V1.md`: roles, contracts, workflow and governance.
- `agents/registry.json`: machine-readable registry of specialized roles.

## Current implementation status

These files define the scientific architecture; they do **not** claim that persistent autonomous agents are running. The registry is declarative and can be used by a future orchestrator. Before enabling model-driven execution, the project must add a controlled runtime, tool permissions, task persistence, logs, retries, budget limits, and human approval gates.

## First operational backlog

1. Review the foundation document against primary literature and adjacent disciplines.
2. Add the complete authorized text of CORE or selected passages; until then the CORE agent remains `needs_source`.
3. Convert each agent contract into typed input/output schemas.
4. Implement a task queue and versioned memory store.
5. Add deterministic tests for validation, provenance, status transitions and audit gates.
6. Connect only the data sources and tools required by each task.
7. Run a dry-run with synthetic data before any live empirical workflow.

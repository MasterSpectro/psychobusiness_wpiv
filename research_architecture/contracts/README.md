# Agent contracts — schema V1

This directory defines machine-readable contracts for task intake and agent deliverables. These schemas are specifications only; no persistent agent runtime is implemented by adding them.

## Files

- `task.schema.json`: task definition, scope, accountable agent, inputs, expected outputs, acceptance criteria and governance metadata.
- `agent-output.schema.json`: standardized agent response with claim-level evidence classes, source traceability, artifacts and limitations.

## Contract rules

1. Every task has a stable ID and an explicit unit of analysis and claim level.
2. Inputs are versioned artifact references with SHA-256 checksums; missing or unverified sources must remain labelled.
3. Agent outputs separate claims from artifacts and limitations.
4. Claims are classified as observation, hypothesis, interpretation, estimate, prediction or causal conclusion.
5. The status `accepted` is a workflow state, not a claim of final truth.
6. Scientific acceptance and sensitive actions require human approval.
7. No schema authorizes an agent to access a data source or execute tools; permissions belong to a future runtime.

## Validation status

The JSON schema files are syntactically valid JSON. A JSON parse check is not equivalent to full JSON Schema validation. Before runtime integration, add a validator pinned to a declared JSON Schema implementation and test both valid and invalid fixtures, including missing provenance, invalid hashes, unsupported statuses and causal claims without an identification record.

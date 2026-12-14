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

The contracts are validated with JSON Schema Draft 2020-12 using the pinned `jsonschema==4.23.0` test dependency. The test suite includes valid and invalid task/output fixtures, provenance and SHA-256 checks, a causal-claim identification gate, and deterministic workflow-transition rules. GitHub Actions runs the suite on pushes to the foundation branch and relevant pull requests. A passing test suite validates these contracts and rules only; it does not validate scientific findings or implement an autonomous runtime.


## Test execution

From the repository root:

```bash
python -m pip install -r research_architecture/tests/requirements-test.txt
python -m unittest discover -s research_architecture/tests -v
```

Causal claims must include a non-empty `identification_record` describing the identification strategy and at least one supporting source. The schema gate does not certify that the strategy is valid; scientific review remains mandatory.

# AI Agent Test Scenarios

A structured collection of evaluation scenarios, gold-path definitions, and test cases designed for LLM-based agent testing. Built to simulate real-world developer-adjacent tasks and assess agent behaviour against defined quality criteria.

## Repository Structure

```
ai-agent-test-scenarios/
├── scenarios/
│   ├── file_operations_scenario.json       # File manipulation task scenario
│   ├── api_interaction_scenario.json       # REST API interaction scenario
│   └── browser_task_scenario.json          # Browser-based workflow scenario
├── scripts/
│   ├── validate_scenario.py                # Validates scenario JSON structure
│   └── score_agent_output.py               # Scores agent output against gold path
├── docs/
│   └── scoring_rubric.md                   # Scoring logic and rubric definitions
└── README.md
```

## What This Covers

- **Gold path definition** — each scenario defines the ideal step-by-step agent behaviour
- **Edge case annotation** — scenarios include known failure modes and boundary conditions
- **Scoring logic** — reproducible criteria for evaluating agent outputs
- **Structured formats** — all scenarios authored in JSON for portability and reuse

## Scenario Types

| Scenario | Task Type | Steps | Edge Cases |
|---|---|---|---|
| File operations | File manipulation & CLI | 6 | 3 |
| API interaction | REST API call & response handling | 7 | 4 |
| Browser task | Web-based workflow automation | 8 | 3 |

## How to Use

### Validate a scenario file
```bash
python scripts/validate_scenario.py scenarios/file_operations_scenario.json
```

### Score an agent output against a scenario
```bash
python scripts/score_agent_output.py \
  --scenario scenarios/file_operations_scenario.json \
  --output agent_output.json
```

## Design Principles

- **Reproducibility** — every scenario produces the same expected output given the same inputs
- **Coverage** — scenarios include happy path, edge cases, and failure modes
- **Clarity** — each step is unambiguous and independently verifiable
- **Reusability** — JSON structure is portable across evaluation platforms

## Author

Andrews Nortey — AI Evaluation Specialist  
[linkedin.com/in/andrews-nortey](https://linkedin.com/in/andrews-nortey)

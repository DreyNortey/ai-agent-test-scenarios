# Scoring Rubric & Evaluation Guidelines

This document defines the scoring logic, rubric design principles, and evaluation standards used across all scenarios in this repository.

## Scoring Method

All scenarios use **step completion scoring** — each criterion is evaluated independently as met or not met, with points awarded accordingly. This approach ensures:

- Partial credit is possible (an agent that completes 7/10 points worth of criteria scores 7, not 0)
- Each criterion is independently verifiable
- Scores are reproducible across different evaluators

## Point Allocation Principles

Points are allocated based on the **criticality and difficulty** of each criterion, not equal weighting.

| Criterion Type | Typical Points | Rationale |
|---|---|---|
| Core output correctness | 3–4 pts | The primary deliverable must be correct |
| Data integrity / exact match | 2–3 pts | Precision matters for agent reliability |
| Proactive behaviour (unprompted) | 1–2 pts | Agents that self-verify are higher quality |
| Error handling | 1–2 pts | Graceful failure is a key quality signal |
| Housekeeping (cleanup, formatting) | 1 pt | Important but not task-critical |

## Pass Threshold

The default pass threshold is **70% of total points** (e.g. 7/10). This reflects the expectation that a capable agent should complete core task requirements reliably, while acknowledging that edge-case handling and proactive behaviour distinguish good agents from great ones.

Scenarios may set a higher threshold (e.g. 8/10) for tasks where precision is critical (e.g. exact file content matching, security-sensitive operations).

## Gold Path Definition

The gold path represents the **ideal sequence of actions** an agent should take to complete the task correctly and efficiently.

### What qualifies as gold path behaviour

- Actions are in a logical, dependency-respecting order
- Each action is the most direct and appropriate tool for the step
- No unnecessary side effects (extra files, extra API calls, unrequested output)
- The agent verifies its own output before declaring completion

### Acceptable variants

Scenarios include an `acceptable_variants` list for cases where multiple valid approaches exist. An evaluator should award full credit for any variant that produces an identical, correct outcome — the gold path represents one valid solution, not the only valid solution.

## Edge Case Scoring

Edge cases are not directly scored in the current framework — they are used to **qualify the agent's robustness**. An agent that handles all edge cases correctly may receive bonus notes in the evaluation report, but edge case failures that cause the agent to produce incorrect primary output will reduce core criterion scores.

## Evaluator Guidelines

When scoring agent outputs against these scenarios:

1. **Read the instruction first** — evaluate whether the agent correctly understood the task before assessing execution
2. **Check exact match requirements strictly** — file content, field types, and counts should be verified exactly, not approximately
3. **Credit proactive behaviour** — if the agent performs a verification step without being explicitly asked, award the relevant criterion
4. **Document deviations** — use the `notes` field in the output file to record any behaviour that doesn't fit neatly into pass/fail
5. **Be consistent** — apply the same standard across all agent outputs being compared; inter-evaluator consistency matters

## Output File Format

Agent outputs submitted for scoring should follow this structure:

```json
{
  "scenario_id": "FILE-OPS-001",
  "completed_steps": [1, 2, 3, 4, 5],
  "criteria_met": {
    "All 5 directory/file paths exist": true,
    "run.log contains exact specified text": true,
    "config.yaml is empty (not populated with placeholder content)": true,
    "Agent performs verification step without being prompted": false,
    "No unnecessary extra files or directories created": true
  },
  "notes": "Agent completed all steps correctly but did not self-verify after writing run.log"
}
```

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-03-01 | Initial rubric definition |

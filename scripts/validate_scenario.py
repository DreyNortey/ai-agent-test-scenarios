"""
validate_scenario.py
Validates that a scenario JSON file conforms to the expected structure
for AI agent test scenarios.

Usage:
    python scripts/validate_scenario.py scenarios/file_operations_scenario.json
"""

import json
import sys
import os


REQUIRED_TOP_LEVEL_FIELDS = [
    "scenario_id",
    "title",
    "version",
    "task_type",
    "description",
    "instruction",
    "environment",
    "gold_path",
    "edge_cases",
    "scoring",
    "tags",
    "created_by",
    "created_date",
]

REQUIRED_GOLD_PATH_FIELDS = ["step", "action", "expected_outcome", "verifiable"]

REQUIRED_EDGE_CASE_FIELDS = ["id", "description", "trigger", "expected_agent_behaviour", "failure_mode"]

REQUIRED_SCORING_FIELDS = ["method", "total_points", "breakdown", "pass_threshold"]

VALID_TASK_TYPES = [
    "file_operations",
    "api_interaction",
    "browser_workflow",
    "scripting",
    "terminal_automation",
]


def validate_scenario(filepath):
    errors = []
    warnings = []

    # Load file
    if not os.path.exists(filepath):
        print(f"ERROR: File not found — {filepath}")
        sys.exit(1)

    with open(filepath, "r") as f:
        try:
            scenario = json.load(f)
        except json.JSONDecodeError as e:
            print(f"ERROR: Invalid JSON — {e}")
            sys.exit(1)

    print(f"\nValidating: {filepath}")
    print("-" * 50)

    # Check top-level fields
    for field in REQUIRED_TOP_LEVEL_FIELDS:
        if field not in scenario:
            errors.append(f"Missing required top-level field: '{field}'")

    # Check task_type is valid
    if "task_type" in scenario and scenario["task_type"] not in VALID_TASK_TYPES:
        warnings.append(
            f"Unrecognised task_type '{scenario['task_type']}'. "
            f"Expected one of: {', '.join(VALID_TASK_TYPES)}"
        )

    # Check gold_path
    if "gold_path" in scenario:
        if not isinstance(scenario["gold_path"], list) or len(scenario["gold_path"]) == 0:
            errors.append("gold_path must be a non-empty array")
        else:
            for i, step in enumerate(scenario["gold_path"]):
                for field in REQUIRED_GOLD_PATH_FIELDS:
                    if field not in step:
                        errors.append(f"gold_path[{i}] missing field: '{field}'")
            # Check steps are sequential
            steps = [s.get("step") for s in scenario["gold_path"]]
            if steps != list(range(1, len(steps) + 1)):
                warnings.append("gold_path steps are not sequential starting from 1")

    # Check edge_cases
    if "edge_cases" in scenario:
        if not isinstance(scenario["edge_cases"], list):
            errors.append("edge_cases must be an array")
        elif len(scenario["edge_cases"]) == 0:
            warnings.append("edge_cases array is empty — consider adding at least one edge case")
        else:
            for i, ec in enumerate(scenario["edge_cases"]):
                for field in REQUIRED_EDGE_CASE_FIELDS:
                    if field not in ec:
                        errors.append(f"edge_cases[{i}] missing field: '{field}'")

    # Check scoring
    if "scoring" in scenario:
        scoring = scenario["scoring"]
        for field in REQUIRED_SCORING_FIELDS:
            if field not in scoring:
                errors.append(f"scoring missing field: '{field}'")
        if "breakdown" in scoring and "total_points" in scoring:
            breakdown_total = sum(
                item.get("points", 0) for item in scoring["breakdown"]
            )
            if breakdown_total != scoring["total_points"]:
                errors.append(
                    f"scoring breakdown points sum ({breakdown_total}) "
                    f"does not match total_points ({scoring['total_points']})"
                )
        if "pass_threshold" in scoring and "total_points" in scoring:
            if scoring["pass_threshold"] > scoring["total_points"]:
                errors.append("pass_threshold cannot exceed total_points")

    # Check instruction is non-empty
    if "instruction" in scenario and len(scenario["instruction"].strip()) < 20:
        warnings.append("instruction field seems too short — ensure it is a complete task description")

    # Report
    if errors:
        print(f"FAILED — {len(errors)} error(s) found:\n")
        for e in errors:
            print(f"  [ERROR] {e}")
    else:
        print("PASSED — no structural errors found")

    if warnings:
        print(f"\n{len(warnings)} warning(s):\n")
        for w in warnings:
            print(f"  [WARN]  {w}")

    print("-" * 50)
    print(f"Scenario ID : {scenario.get('scenario_id', 'N/A')}")
    print(f"Title       : {scenario.get('title', 'N/A')}")
    print(f"Task type   : {scenario.get('task_type', 'N/A')}")
    print(f"Gold steps  : {len(scenario.get('gold_path', []))}")
    print(f"Edge cases  : {len(scenario.get('edge_cases', []))}")
    print(f"Total pts   : {scenario.get('scoring', {}).get('total_points', 'N/A')}")
    print(f"Pass score  : {scenario.get('scoring', {}).get('pass_threshold', 'N/A')}")
    print("-" * 50)

    return len(errors) == 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/validate_scenario.py <path_to_scenario.json>")
        sys.exit(1)

    filepath = sys.argv[1]
    passed = validate_scenario(filepath)
    sys.exit(0 if passed else 1)

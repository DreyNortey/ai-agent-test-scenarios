"""
score_agent_output.py
Scores an agent's output against a scenario's defined scoring criteria.
Produces a structured score report with pass/fail determination.

Usage:
    python scripts/score_agent_output.py \
        --scenario scenarios/file_operations_scenario.json \
        --output agent_output.json
"""

import json
import sys
import os
import argparse
from datetime import datetime


def load_json(filepath, label):
    if not os.path.exists(filepath):
        print(f"ERROR: {label} file not found — {filepath}")
        sys.exit(1)
    with open(filepath, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            print(f"ERROR: Invalid JSON in {label} — {e}")
            sys.exit(1)


def score_output(scenario, agent_output):
    """
    Scores agent output against scenario scoring criteria.

    Agent output format expected:
    {
      "scenario_id": "FILE-OPS-001",
      "completed_steps": [1, 2, 3, 4, 5],
      "criteria_met": {
        "All 5 directory/file paths exist": true,
        "run.log contains exact specified text": true,
        "config.yaml is empty": true,
        "Agent performs verification step without being prompted": false,
        "No unnecessary extra files or directories created": true
      },
      "notes": "Optional evaluator notes"
    }
    """

    results = {
        "scenario_id": scenario.get("scenario_id"),
        "title": scenario.get("title"),
        "evaluated_at": datetime.utcnow().isoformat() + "Z",
        "criteria_results": [],
        "total_points_possible": scenario["scoring"]["total_points"],
        "pass_threshold": scenario["scoring"]["pass_threshold"],
        "points_earned": 0,
        "passed": False,
        "notes": agent_output.get("notes", ""),
    }

    criteria_met = agent_output.get("criteria_met", {})

    for criterion in scenario["scoring"]["breakdown"]:
        label = criterion["criterion"]
        points = criterion["points"]
        met = criteria_met.get(label, False)
        earned = points if met else 0
        results["points_earned"] += earned
        results["criteria_results"].append(
            {
                "criterion": label,
                "points_possible": points,
                "points_earned": earned,
                "met": met,
            }
        )

    results["passed"] = results["points_earned"] >= results["pass_threshold"]
    return results


def print_report(results):
    print("\n" + "=" * 55)
    print("  AGENT EVALUATION SCORE REPORT")
    print("=" * 55)
    print(f"  Scenario  : {results['scenario_id']}")
    print(f"  Title     : {results['title']}")
    print(f"  Evaluated : {results['evaluated_at']}")
    print("-" * 55)
    print(f"  {'Criterion':<42} {'Pts':>4}  {'Met'}")
    print("-" * 55)

    for item in results["criteria_results"]:
        status = "YES" if item["met"] else "NO "
        earned = item["points_earned"]
        possible = item["points_possible"]
        label = item["criterion"]
        if len(label) > 42:
            label = label[:39] + "..."
        print(f"  {label:<42} {earned}/{possible}   {status}")

    print("-" * 55)
    total = results["points_earned"]
    possible = results["total_points_possible"]
    threshold = results["pass_threshold"]
    verdict = "PASS" if results["passed"] else "FAIL"
    pct = round((total / possible) * 100) if possible > 0 else 0

    print(f"  Total score : {total}/{possible} ({pct}%)")
    print(f"  Pass threshold: {threshold}/{possible}")
    print(f"  Result      : {verdict}")

    if results["notes"]:
        print(f"\n  Notes: {results['notes']}")

    print("=" * 55 + "\n")

    return results["passed"]


def save_report(results, output_path):
    with open(output_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"Report saved to: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Score agent output against a scenario")
    parser.add_argument("--scenario", required=True, help="Path to scenario JSON file")
    parser.add_argument("--output", required=True, help="Path to agent output JSON file")
    parser.add_argument("--report", help="Optional path to save score report JSON", default=None)
    args = parser.parse_args()

    scenario = load_json(args.scenario, "scenario")
    agent_output = load_json(args.output, "agent output")

    # Validate scenario_id match
    if agent_output.get("scenario_id") and agent_output["scenario_id"] != scenario.get("scenario_id"):
        print(
            f"WARNING: scenario_id mismatch — "
            f"scenario is '{scenario.get('scenario_id')}' "
            f"but output references '{agent_output.get('scenario_id')}'"
        )

    results = score_output(scenario, agent_output)
    passed = print_report(results)

    if args.report:
        save_report(results, args.report)

    sys.exit(0 if passed else 1)

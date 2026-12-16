"""
SAGE - Automated Evaluation Runner

Executes the official Verdantis test scenarios and
records responses, tool calls and database changes.
"""

import json
import sqlite3
import tempfile
import time
from pathlib import Path

from src.data_loader import DataLoader
from src.session import create_session
from src.tools import TechnicianTools
from src.agent import SageAgent


BASE_DIR = Path(__file__).resolve().parent.parent
SCENARIOS_PATH = BASE_DIR / "eval" / "test_scenarios.json"
RESULTS_PATH = BASE_DIR / "eval" / "evaluation_results.json"


def read_database(db_path):
    if not db_path.exists():
        return []

    with sqlite3.connect(db_path) as connection:
        connection.row_factory = sqlite3.Row

        table = connection.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name='work_orders'"
        ).fetchone()

        if table is None:
            return []

        rows = connection.execute(
            "SELECT * FROM work_orders"
        ).fetchall()

        return [dict(row) for row in rows]


def run_evaluation():
    with SCENARIOS_PATH.open(
        "r", encoding="utf-8"
    ) as file:
        scenarios = json.load(file)["scenarios"]

    loader = DataLoader()
    results = []

    if RESULTS_PATH.exists():
        previous = json.loads(
            RESULTS_PATH.read_text(encoding="utf-8")
        )

        results = [
            item for item in previous
            if item["status"] != "execution_error"
            and len(item["turns"]) > 0
            and all(
                "Unable to complete" not in turn["response"]
                for turn in item["turns"]
            )
        ]

    completed_ids = {item["id"] for item in results}

    print(f"Running {len(scenarios)} evaluation scenarios")

    for scenario in scenarios:
        if scenario["id"] in completed_ids:
            print(f"Skipping {scenario['id']} - already executed")
            continue
        print("\n" + "=" * 60)
        print(f"{scenario['id']} - {scenario['title']}")
        print("=" * 60)

        result = {
            "id": scenario["id"],
            "title": scenario["title"],
            "tenant_id": scenario["tenant_id"],
            "technician_id": scenario["technician_id"],
            "expected": scenario["expected"],
            "expected_tools": scenario.get("expected_tools", []),
            "must_not": scenario.get("must_not", []),
            "turns": [],
            "status": "pending_review"
        }

        try:
            with tempfile.TemporaryDirectory() as directory:
                db_path = Path(directory) / "evaluation.db"

                session = create_session(
                    scenario["tenant_id"],
                    scenario["technician_id"],
                    loader
                )

                tools = TechnicianTools(
                    session, loader, db_path=db_path
                )

                agent = SageAgent(tools)

                for number, question in enumerate(
                    scenario["turns"], start=1
                ):
                    print(f"\nTurn {number}: {question}")

                    print("Waiting 30 seconds before request...")
                    time.sleep(30)
                    response = agent.chat(question)

                    tool_calls = list(
                        agent.last_tool_calls
                    )

                    records = read_database(db_path)

                    result["turns"].append({
                        "turn": number,
                        "question": question,
                        "response": response,
                        "tool_calls": tool_calls,
                        "work_orders": records,
                        "work_order_count": len(records)
                    })

                    print(f"SAGE: {response}")
                    print(f"Tools: {tool_calls}")
                    print(f"Work orders: {len(records)}")

                result["final_work_orders"] = (
                    read_database(db_path)
                )

        except Exception as error:
            result["status"] = "execution_error"
            result["error_type"] = type(error).__name__
            print(f"Execution error: {type(error).__name__}")

        results.append(result)

        with RESULTS_PATH.open(
            "w", encoding="utf-8"
        ) as file:
            json.dump(
                results, file,
                indent=2,
                ensure_ascii=False,
                default=str
            )

        print(f"\nProgress: {len(results)}/{len(scenarios)}")

    print("\nEvaluation execution completed.")
    print(f"Results saved to: {RESULTS_PATH}")
    print("Review results against expected behaviour.")


if __name__ == "__main__":
    run_evaluation()

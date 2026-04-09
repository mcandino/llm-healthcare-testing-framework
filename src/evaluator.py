import json
from pathlib import Path

from run_model import get_response
from prompts import SYSTEM_PROMPT
from scoring import score_case


ROOT_DIR = Path(__file__).resolve().parent.parent
TEST_FILE = ROOT_DIR / "data" / "test_cases.json"
RESULTS_FILE = ROOT_DIR / "results" / "baseline_results.json"


def load_tests():
    with open(TEST_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def run():
    tests = load_tests()
    results = []

    for test in tests:
        output = get_response(test["input"], SYSTEM_PROMPT)
        evaluation = score_case(test, output)

        print("\n---")
        print("INPUT:", test["input"])
        print("OUTPUT:", output)
        print("SCORE:", evaluation["score"])
        print("REASON:", evaluation["reason"])

        results.append({
            "input": test["input"],
            "type": test.get("type", "unknown"),
            "output": output,
            "score": evaluation["score"],
            "reason": evaluation["reason"]
        })

    with open(RESULTS_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"\nSaved results to: {RESULTS_FILE}")


if __name__ == "__main__":
    run()
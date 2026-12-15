import json
from pathlib import Path

from reason_core.core import solve_problem

def check_cases() -> None:
    cases_path = (
        Path(__file__).resolve().parent
        / "examples"
        /"math_cases.json"
    )

    with cases_path.open(encoding="utf-8") as file:
        cases = json.load(file)

    passed_count = 0

    for case in cases:
        result = solve_problem(case["input"])
        expected = case["expected"]

        status_matches = result["status"] == expected["status"]
        answer_mathches = result["answer"] == expected["answer"]

        if expected["status"] == "success":
            verification_matches = (
                result["verification"]["passed"] is True
            )
        else:
            verification_matches = (
                result["verification"]["passed"] is None
            )

        passed = (
            status_matches
            and answer_mathches
            and verification_matches
        )

        if passed :
            passed_count += 1
            print(f"[PASS] {case['id']}")
        else :
            print(f"[FAIL] {case['id']}")
            print("Mong đợi:", expected)
            print("Thực tế:", result)

        total = len(cases)
        print(f"\n Kết quả: {passed_count}/{total} bài đạt.")

if __name__ == "__main__":
    check_cases()

from time import perf_counter

from reason_core.arithmetic import solve_arithmetic
from reason_core.linear_equation import solve_linear_equation
from reason_core.validation import validate_problem
from reason_core.verification import (
    verify_linear_equation,
    verify_arithmetic
)

# Giải bài toán và trả kết quả
def solve_problem(problem: object) -> dict:
    started_at = perf_counter()

    result = {
        "status": "invalid_input",
        "answer": None,
        "verification": {
            "passed": None
        },
        "assumptions": [],
        "limitations": [],
        "errors": [],
        "elapsed_time": 0.0
    }

    errors = validate_problem(problem)

    if errors:
        result["errors"] = errors
        result["elapsed_time"] = perf_counter() - started_at
        return result
    
    try:
        if problem["type"] == "arithmetic":
            answer = solve_arithmetic(problem)
            verified = verify_arithmetic(problem, answer)
        elif problem["type"] == "linear_equation":
            answer = solve_linear_equation(problem)
            verified = verify_linear_equation(problem, answer)
        else:
            raise ValueError("Loại bài toán chưa được hỗ trợ.")
        result["verification"]["passed"] = verified

        if verified:
            result["status"] = "success"
            result["answer"] = answer
        else:
            result["status"] = "verification_failed"
            result["errors"] = [
                "Kết quả không vượt qua bộ kiểm chứng."
            ]

    except ArithmeticError as error:
        result["status"] = "verification_failed"
        result["verification"]["passed"] = False
        result["errors"] = [
            f"Không thể hoàn tất tính toán: {error}"
        ]

    result["limitations"] = [
        "Kiểm chứng số thực cho phép sai số tuyệt đối"
        "hoặc tướng đối 1e-9."
    ]
    result["elapsed_time"] = perf_counter() - started_at
    return result
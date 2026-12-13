from reason_core.validation import is_valid_number, validate_problem
"""Giải phương trình 1 ẩn"""
def solve_linear_equation(problem: dict) -> dict:
    errors = validate_problem(problem)

    if errors:
        raise ValueError("; ".join(errors))

    if problem["type"] != "linear_equation":
        raise ValueError("Hàm này chỉ giải phương trình bậc một ẩn.")

    a = problem["a"]
    b = problem["b"]

    if a == 0:
        if b == 0:
            return{
                "solution_type": "infinite",
                "x": None
            }
        return  {
            "solution_type": "none",
            "x": None
        }

    x = -b/a
    if not is_valid_number(x):
        raise ArithmeticError("Nghiệm tính được không phải số hữu hạn.")

    return {
        "solution_type": "unique",
        "x":x
    }
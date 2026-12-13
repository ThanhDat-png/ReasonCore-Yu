from reason_core.validation import is_valid_number, validate_problem
"""Hàm giải toán số học arthmetic"""
def solve_arithmetic(problem: dict) -> int | float:
    errors = validate_problem(problem)

    if errors:
        raise ValueError(";".join(errors))
    if problem["type"] != "arithmetic":
        raise ValueError("Hàm này chỉ giải bài toán arithmetic")

    operation = problem["operation"]
    a = problem["a"]
    b = problem["b"]

    if operation == "add":
        answer = a + b
    elif operation == "subtract":
        answer = a - b
    elif operation == "multiply":
        answer = a * b
    else:
        answer = a / b

    if not is_valid_number(answer):
        raise ArithmeticError("Kết quả không phải số hữu hạn.")
    return answer
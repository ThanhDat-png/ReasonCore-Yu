import math
"""Kiểm tra giá trị nguyên hoặc thực"""
def is_valid_number(value: object) -> bool:
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    if isinstance(value, float):
        return math.isfinite(value)

    return False
"""Kiểm tra đầu vào"""
def validate_problem(problem: object) -> list[str]:
    if not isinstance(problem, dict):
        return ["Đầu vào phải là một object Json"]

    problem_type = problem.get("type")

    if problem_type not in ("arithmetic", "linear_equation"):
        return ["type phải là arithmetic hoặc linear_equation."]

    errors = []

    for field in ("a","b"):
        if field not in problem:
            errors.append(f"Thiếu trường {field}.")
        elif not is_valid_number(problem[field]):
            errors.append(f"Trường {field} phải là số hữu hạn")

    if problem_type == "arithmetic":
        operation = problem.get("operation")

        if operation not in ("add", "subtract","multiply","divide"):
            errors.append("operation phải là add, subtract, multiply hoặc divide")
        elif operation == "divide":
            if is_valid_number(problem.get("b")) and problem["b"] == 0:
                errors.append("Không thể chia cho 0.")

    return errors
import math

from reason_core.validation import is_valid_number, validate_problem

def verify_linear_equation(problem: dict, answer: object) -> bool:
    if validate_problem(problem):
        return False

    if problem["type"] != "linear_equation":
        return False

    if not isinstance(answer, dict):
        return False

    if "solution_type" not in answer or "x" not in answer:
        return False

    a = problem["a"]
    b = problem["b"]

    solution_type = answer["solution_type"]
    x = answer["x"]

    if a == 0:
        if b == 0:
            return solution_type == "infinite" and x is None

        return solution_type == "none" and x is None
    
    if solution_type != "unique" :
        return False
    
    if not is_valid_number(x):
        return False
    
    try:
        left = a * x
        right = -b

        if not is_valid_number(left):
            return False

        return math.isclose(
            left,
            right,
            rel_tol=1e-9,
            abs_tol=1e-9
        )
    except (OverflowError, TypeError, ValueError):
        return False

# Kiểm tra kết quả số học
def verify_arithmetic(problem: dict, answer: object) -> bool:
    from fractions import Fraction

    if validate_problem(problem):
        return False

    if problem["type"] != "arithmetic":
        return False

    if not is_valid_number(answer):
        return False

    a = Fraction(problem["a"])
    b = Fraction(problem["b"])
    actual = Fraction(answer)

    operation = problem["operation"]

    if operation == "add":
        excepted = a + b
    elif operation == "subtract":
        excepted = a - b
    elif operation == "multiply":
        excepted = a * b
    else:
        excepted = a / b

    if isinstance(answer, int):
        return actual == excepted

    tolerance = max(
        Fraction(1, 1_000_000_000),
        abs(excepted) * Fraction(1, 1_000_000_000)
    )
    return abs(actual - excepted) <= tolerance
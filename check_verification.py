from reason_core.linear_equation import solve_linear_equation
from reason_core.verification import verify_linear_equation


problem = {
    "type": "linear_equation",
    "a": 2,
    "b": -6
}

answer = solve_linear_equation(problem)

print("Kết quả bộ giải:", answer)
print("Kiểm chứng:", verify_linear_equation(problem, answer))

wrong_answer = {
    "solution_type": "unique",
    "x": 4
}

print(
    "Kiểm chứng nghiệm sai:",
    verify_linear_equation(problem, wrong_answer)
)

print(
    "Kiểm chứng vô nghiệm:",
    verify_linear_equation(
        {"type": "linear_equation", "a": 0, "b": 5},
        {"solution_type": "none", "x": None}
    )
)

print(
    "Kiểm chứng vô số nghiệm:",
    verify_linear_equation(
        {"type": "linear_equation", "a": 0, "b": 0},
        {"solution_type": "infinite", "x": None}
    )
)

from reason_core.arithmetic import solve_arithmetic
from reason_core.verification import verify_arithmetic


arithmetic_problem = {
    "type": "arithmetic",
    "operation": "add",
    "a": 2,
    "b": 3
}

arithmetic_answer = solve_arithmetic(arithmetic_problem)

print("Kết quả số học:", arithmetic_answer)

print(
    "Kiểm chứng số học:",
    verify_arithmetic(arithmetic_problem, arithmetic_answer)
)

print(
    "Kiểm chứng số học sai:",
    verify_arithmetic(arithmetic_problem, 6)
)

print(
    "Kiểm chứng phép chia:",
    verify_arithmetic(
        {
            "type": "arithmetic",
            "operation": "divide",
            "a": 7,
            "b": 2
        },
        3.5
    )
)
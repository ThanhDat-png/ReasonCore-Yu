import json
from reason_core.core import solve_problem

problem = {
    "type": "linear_equation",
    "a": 2,
    "b": -6
}

result = solve_problem(problem)
print(json.dumps(result, ensure_ascii=False, indent=2))
import ast
import operator
import io
from contextlib import redirect_stdout


BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

CMP_OPS = {
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
}


def evaluate(node, variables):
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float, str, bool)):
            return node.value
        raise ValueError("Unsupported value")

    if isinstance(node, ast.Name):
        if node.id in variables:
            return variables[node.id]
        raise ValueError(f"Unknown variable: {node.id}")

    if isinstance(node, ast.BinOp):
        op = BIN_OPS.get(type(node.op))
        if not op:
            raise ValueError("Unsupported operator")

        left = evaluate(node.left, variables)
        right = evaluate(node.right, variables)

        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Power is too large")

        return op(left, right)

    if isinstance(node, ast.UnaryOp):
        value = evaluate(node.operand, variables)

        if isinstance(node.op, ast.USub):
            return -value
        if isinstance(node.op, ast.UAdd):
            return +value
        if isinstance(node.op, ast.Not):
            return not value

    if isinstance(node, ast.Compare):
        left = evaluate(node.left, variables)

        for op_node, comparator in zip(node.ops, node.comparators):
            op = CMP_OPS.get(type(op_node))
            if not op:
                raise ValueError("Unsupported comparison")

            right = evaluate(comparator, variables)

            if not op(left, right):
                return False

            left = right

        return True

    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Unsupported function call")

        args = [evaluate(arg, variables) for arg in node.args]

        if node.func.id == "range":
            if len(args) not in (1, 2, 3):
                raise ValueError("Invalid range")

            values = range(*args)

            if len(values) > 1000:
                raise ValueError("Loop is too large")

            return values

        if node.func.id == "print":
            print(*args)
            return None

    raise ValueError("Unsupported Python expression")


def run_statements(statements, variables):
    for statement in statements:

        if isinstance(statement, ast.Assign):
            if len(statement.targets) != 1:
                raise ValueError("Only one assignment is allowed")

            target = statement.targets[0]

            if not isinstance(target, ast.Name):
                raise ValueError("Invalid assignment")

            variables[target.id] = evaluate(
                statement.value, variables
            )

        elif isinstance(statement, ast.Expr):
            evaluate(statement.value, variables)

        elif isinstance(statement, ast.If):
            condition = evaluate(statement.test, variables)

            if condition:
                run_statements(statement.body, variables)
            else:
                run_statements(statement.orelse, variables)

        elif isinstance(statement, ast.For):
            if not isinstance(statement.target, ast.Name):
                raise ValueError("Invalid loop variable")

            values = evaluate(statement.iter, variables)

            if not isinstance(values, range):
                raise ValueError("Only range() loops are allowed")

            for value in values:
                variables[statement.target.id] = value
                run_statements(statement.body, variables)

            run_statements(statement.orelse, variables)

        else:
            raise ValueError(
                f"Unsupported statement: {type(statement).__name__}"
            )


def execute_code(code):
    output = io.StringIO()

    try:
        tree = ast.parse(code)
        variables = {}

        with redirect_stdout(output):
            run_statements(tree.body, variables)

        return {
            "success": True,
            "output": output.getvalue(),
            "error": ""
        }

    except Exception as error:
        return {
            "success": False,
            "output": output.getvalue(),
            "error": str(error)
        }
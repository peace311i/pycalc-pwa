# main.py - safe expression evaluator for the calculator
import ast
import operator as op

_ALLOWED = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.Mod: op.mod,
    ast.USub: op.neg,
    ast.UAdd: op.pos,
}

def _eval(node):
    if isinstance(node, ast.Num):
        return node.n
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numbers are allowed")
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED:
        return _ALLOWED[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED:
        return _ALLOWED[type(node.op)](_eval(node.operand))
    if isinstance(node, ast.Expr):
        return _eval(node.value)
    if isinstance(node, ast.Tuple):
        raise ValueError("Tuples not allowed")
    raise ValueError("Invalid expression")

def evaluate(expr: str):
    """Safely evaluate a simple arithmetic expression with + - * / ** % and ()."""
    try:
        tree = ast.parse(expr, mode='eval')
        return _eval(tree.body)
    except ZeroDivisionError:
        return "Division by zero"
    except Exception:
        return "Error"

import datetime
import ast
import operator
from .registry import register_tool

@register_tool(
    name="get_current_time",
    description="Get the current date and time. Input: none needed."
)
def get_current_time(input_str: str = "") -> str:
    return datetime.datetime.now().strftime("%A, %d %B %Y, %I:%M %p")

@register_tool(
    name="calculator",
    description="Evaluate a math expression safely, e.g. '12*7+3'. Input: the math expression as a string."
)
def calculator(expression: str) -> str:
    ops = {
        ast.Add: operator.add, ast.Sub: operator.sub,
        ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.Pow: operator.pow, ast.USub: operator.neg,
    }

    def _eval(node):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.BinOp):
            return ops[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp):
            return ops[type(node.op)](_eval(node.operand))
        raise ValueError("Unsupported expression")

    try:
        tree = ast.parse(expression, mode="eval").body
        if not tree:
            return "Empty expression"
        return str(_eval(tree))
    except Exception:
        return "Could not calculate that."

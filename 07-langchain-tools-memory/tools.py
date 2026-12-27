# AI Engineering Course - Video 7: LangChain Tools & Memory
# pip install langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

import ast
import operator
from datetime import date
from langchain.tools import tool

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.USub: operator.neg}

def _eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.operand))
    raise ValueError("only + - * / and numbers are allowed")

@tool
def calculator(expression: str) -> str:
    """Evaluate basic arithmetic, like '18 * 3 + 4'. Use it for any math."""
    try:
        return str(_eval(ast.parse(expression, mode="eval").body))
    except Exception as err:
        return f"Error: {err}"

@tool
def get_today() -> str:
    """Return today's date as YYYY-MM-DD."""
    return date.today().isoformat()


if __name__ == "__main__":
    print(calculator.name, "-", calculator.description)
    print(calculator.args)
    print(calculator.invoke({"expression": "18 * 3 + 4"}))

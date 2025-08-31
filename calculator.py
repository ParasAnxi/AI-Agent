from langchain.tools import tool
@tool
def sum(a: float, b: float) -> str:
    """Useful for performic basic addition / + operation"""
    return f"The sum of {a} and {b} is {a + b}"
@tool
def sub(a: float, b: float) -> str:
    """Useful for performic basic subtraction / - operation"""
    return f"The difference of {a} and {b} is {a - b}"
@tool
def division(a: float, b: float) -> str:
    """Useful for performic basic division / / operation"""
    return f"The difference of {a} and {b} is {a / b}"
@tool
def multiply(a: float, b: float) -> str:
    """Useful for performic basic multiplication / * operation"""
    return f"The difference of {a} and {b} is {a * b}"

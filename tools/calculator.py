# tools/calculator.py
import math
import numexpr as ne
from langchain_core.tools import tool, Tool

@tool("Math Sum", return_direct=True)
def sum(a: float, b: float) -> float:
    """Returns the sum of two numbers (a + b)."""
    return a + b

@tool("Math Subtraction", return_direct=True)
def sub(a: float, b: float) -> float:
    """Returns the difference between two numbers (a - b)."""
    return a - b

@tool("Math Multiplication", return_direct=True)
def multiply(a: float, b: float) -> float:
    """Returns the product of two numbers (a * b)."""
    return a * b

@tool("Math Division", return_direct=True)
def divide(a: float, b: float) -> float:
    """Returns the division between two numbers (a / b). Keep in mind that division by zero is not allowed."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def calculator(expression: str) -> str:
    """Use 'numexpr' to handle python syntaxed mathematical operations."""
    local_dict = {"pi": math.pi, "e": math.e}
    result = ne.evaluate(expression.strip(),
                         global_dict={},        # niente variabili globali per sicurezza
                         local_dict=local_dict) # costanti matematiche utili
    return str(result)

calculator_tool = Tool(
    name="Calculator",
    func=calculator, 
    description=(
        "A tool that handles complex mathematical expressions written in python syntax"
        "Use this tool only for hardest mathematical tasks if the straightforward tools are not enough"
        """
        When using this tool, you need to handle the expression following the mathematical order of the operations.
        You NEED to use parentheses to group operations.
        Keep in mind that the ** is used for the power operator
        E.G:
            37593 * 67 is a multiplication
            (37593**2) is a power operation
            (37593**(1/2)) is a square root
        """
    ),
)
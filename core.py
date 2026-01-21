from enum import Enum

class Operation (str, Enum):
    SUMA= "+"
    RESTA= "-"
    MULTIPLICACION= "*"
    

def calculate(op: Operation, num1: float, num2: float) -> float:
    if op == Operation.SUMA:
        return num1 + num2
    elif op == Operation.RESTA:
        return num1 - num2
    elif op == Operation.MULTIPLICACION:
        return num1 * num2

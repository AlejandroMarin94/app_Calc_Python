from enum import Enum

class Operation (str, Enum):
    SUMA= "+"
    

def calculate(op: Operation, num1: float, num2: float) -> float:
    if op == Operation.SUMA:
        return num1 + num2

from enum import Enum

class Operation (str, Enum):
    SUMA= "+"
    RESTA= "-"
    MULTIPLICACION= "*"
    POTENCIA= "^"
    DIVISION = "/"
    

def calculate(op: Operation, num1: float, num2: float) -> float:
    if op == Operation.SUMA:
        return num1 + num2
    elif op == Operation.RESTA:
        return num1 - num2
    elif op == Operation.MULTIPLICACION:
        return num1 * num2
    elif op == Operation.POTENCIA:
        return num1 ** num2
    elif op == Operation.DIVISION:
        if num2 == 0:
            raise ZeroDivisionError("No se puede dividir por cero.")
        return num1 / num2
    else:
        raise ValueError(f"Operacion no soportada: {op}")

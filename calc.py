from core import Operation, calculate
import sys
from typing import Optional, List


def main(argv: Optional[List[str]] = None) -> None:
    if argv is None:
        argv = sys.argv[1:]

    if len(argv) != 3:
        print("Uso: calc.py <operation> <num1> <num2>")
        print("Operaciones soportadas: +")
        sys.exit(1)

    op_str, num1_str, num2_str = argv

    try:
        op= Operation(op_str)
        num1 = float (num1_str)
        num2 = float (num2_str)
        result = calculate(op, num1, num2)
        print (f"Resultado: {result}")
    except ValueError as ve:
        print(f"Error: {ve}")
        sys.exit(2)
        
    except ZeroDivisionError as ze:
        print(f"Error: {ze}")
        sys.exit(3)
if __name__ == "__main__":
    main()
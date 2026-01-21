from core import Operation, calculate
import sys
from typing import Optional, List


""" Para simplificar la llamada desde la terminal 
def main() -> None:
    argv= sys.argv[1:]"""

def main(argv: Optional[List[str]] = None) -> None:
    if argv is None:
        argv = sys.argv[1:]

    if len(argv) != 3:
        print("Uso: calc.py <operation> <num1> <num2>")
        print("Operaciones soportadas: +, -, *, ^, /")
        sys.exit(1)

        #exit code 1 indica error en los argumentos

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

        # exit code 2 indica error en el valor de los argumentos
        
    except ZeroDivisionError as ze:
        print(f"Error: {ze}")
        sys.exit(3)

        # exit code 3 indica error de division por cero

        #Esta linea permite ejecutar la funcion sin usar main, usando el nombre del archivo directamente


        # Esta línea permite ejecutar main() cuando el archivo se ejecuta directamente
        # desde la terminal, pero evita ejecutarlo si el archivo es importado desde otro módulo
if __name__ == "__main__":
    main()
import pytest
from ..core import Operation, calculate

def test_calculate_suma_positivos():
    assert calculate(Operation.SUMA, 5, 5) == 10

def test_calculate_suma_negativos():
    assert calculate(Operation.SUMA, -5, -5)== -10

def test_calculate_suma_decimales():
    assert calculate(Operation.SUMA, 5.5, 4.5) == 10.0


def test_calculate_resta_positivos():
    assert calculate(Operation.RESTA, 10, 5) == 5

def test_calculate_resta_negativos():
    assert calculate(Operation.RESTA, -5, -5) == 0

def test_calculate_resta_decimales():
    assert calculate(Operation.RESTA, 5.5, 2.5) == 3.0
    

def test_calculate_multiplicacion_positivos():
    assert calculate(Operation.MULTIPLICACION, 5, 5) == 25

def test_calculate_multiplicacion_negativos():
    assert calculate(Operation.MULTIPLICACION, -5, -5) == 25

def test_calculate_multiplicacion_mixtos():
    assert calculate(Operation.MULTIPLICACION, -5, 5) == -25

def test_calculate_potencia():
    assert calculate(Operation.POTENCIA, 2, 3) == 8

def test_calculate_division_positivos():
    assert calculate(Operation.DIVISION, 10, 2) == 5

def test_calculate_division_negativos():
    assert calculate(Operation.DIVISION, -10, -2) == 5

def test_calculate_division_por_cero():
    with pytest.raises(ZeroDivisionError):
        calculate(Operation.DIVISION, 10, 0)


"""
Módulo de operaciones básicas de una calculadora.
"""

def sumar(a, b):
    """
    Retorna la suma de dos números.

    Args:
        a (int | float): Primer número.
        b (int | float): Segundo número.

    Returns:
        int | float: Resultado de la suma.
    """
    return a + b


def restar(a, b):
    """
    Retorna la resta de dos números.

    Args:
        a (int | float): Primer número.
        b (int | float): Segundo número.

    Returns:
        int | float: Resultado de la resta.
    """
    return a - b


def multiplicar(a, b):
    """
    Retorna la multiplicación de dos números.

    Args:
        a (int | float): Primer número.
        b (int | float): Segundo número.

    Returns:
        int | float: Resultado de la multiplicación.
    """
    return a * b


def dividir(a, b):
    """
    Retorna la división de dos números.

    Args:
        a (int | float): Dividendo.
        b (int | float): Divisor.

    Returns:
        float: Resultado de la división.

    Raises:
        ValueError: Si el divisor es cero.
    """
    if b == 0:
        raise ValueError("No se puede dividir entre cero.")
    return a / b
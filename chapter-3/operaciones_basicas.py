"""Ejemplos rápidos de operaciones básicas para el capítulo 3."""

from fractions import Fraction


def suma_enteros(a: int, b: int) -> int:
    return a + b


def resta_enteros(a: int, b: int) -> int:
    return a - b


def multiplicacion_enteros(a: int, b: int) -> int:
    return a * b


def division_enteros(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("La división entre cero no está permitida")
    return a / b


def suma_fracciones(a: Fraction, b: Fraction) -> Fraction:
    return a + b


def ejemplos_rapidos() -> None:
    # Demostración mínima de operaciones con enteros y fracciones.
    print("Suma de enteros 3 + 4 =", suma_enteros(3, 4))
    print("Resta de enteros 10 - 7 =", resta_enteros(10, 7))
    print("Multiplicación de enteros 6 * 5 =", multiplicacion_enteros(6, 5))
    print("División de enteros 20 / 4 =", division_enteros(20, 4))

    f1 = Fraction(1, 3)
    f2 = Fraction(1, 4)
    print("Suma de fracciones 1/3 + 1/4 =", suma_fracciones(f1, f2))


if __name__ == "__main__":
    ejemplos_rapidos()

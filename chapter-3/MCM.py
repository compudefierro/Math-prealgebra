"""Funciones para calcular el MCM de varios enteros."""

from functools import reduce
from math import gcd


def mcm(*numeros: int) -> int:
	"""Calcula el mínimo común múltiplo (MCM) de dos o más números enteros.

	Se rechazan argumentos con menos de dos valores o que incluyan cero.
	"""

	if len(numeros) < 2:
		raise ValueError("Se requieren al menos dos números enteros.")

	if any(n == 0 for n in numeros):
		raise ValueError("El MCM con cero no está definido.")

	def _lcm(a: int, b: int) -> int:
		# Producto absoluto dividido por el máximo común divisor.
		return abs(a * b) // gcd(a, b)

	return reduce(_lcm, (abs(n) for n in numeros))


def _gcd_sin_librerias(a: int, b: int, mostrar_pasos: bool = False) -> int:
	"""Calcula el MCD usando solo operaciones básicas (algoritmo de Euclides)."""

	a, b = abs(a), abs(b)
	if mostrar_pasos:
		print(f"  MCD({a}, {b}):")
	while b:
		a, b = b, a % b
		if mostrar_pasos:
			print(f"    siguiente -> ({a}, {b})")
	if mostrar_pasos:
		print(f"  MCD resultante: {a}\n")
	return a


def mcm_sin_librerias(*numeros: int, mostrar_pasos: bool = True) -> int:
	"""Calcula el MCM de dos o más enteros sin usar librerías externas.

	Si `mostrar_pasos` es True, imprime cada paso del cálculo.
	"""

	if len(numeros) < 2:
		raise ValueError("Se requieren al menos dos números enteros.")

	if any(n == 0 for n in numeros):
		raise ValueError("El MCM con cero no está definido.")

	resultado = abs(numeros[0])
	if mostrar_pasos:
		print(f"Calculando MCM de {numeros} (sin librerías):")
	for n in numeros[1:]:
		mcd_actual = _gcd_sin_librerias(resultado, n, mostrar_pasos)
		nuevo_resultado = abs(resultado * n) // mcd_actual
		if mostrar_pasos:
			print(f"  Paso con pares ({resultado}, {n}): MCD={mcd_actual}, MCM parcial={nuevo_resultado}\n")
		resultado = nuevo_resultado

	if mostrar_pasos:
		print(f"MCM final: {resultado}\n")
	return resultado


if __name__ == "__main__":
	ejemplo = (12, 15, 20)
	ejemplo2 = (12, 18, 40)
	ejemplo3 = (8, 14, 20)
	ejemplo4 = (6, 8)
	ejemplo5 = (32,36)
	print(f"El MCM de {ejemplo} es {mcm(*ejemplo)}")
	print(f"El MCM de {ejemplo2} es {mcm(*ejemplo2)}")
	print(f"El MCM (sin librerías) de {ejemplo3} es {mcm_sin_librerias(*ejemplo3)}")
	print(f"El MCM (sin librerías) de {ejemplo4} es {mcm_sin_librerias(*ejemplo4)}")
	print(f"El MCM (sin librerías) de {ejemplo5} es {mcm_sin_librerias(*ejemplo5)}")
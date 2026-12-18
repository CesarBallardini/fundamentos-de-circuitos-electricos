"""Ejemplo A.2 (Alexander y Sadiku, 3.ª ed., apéndice A, sección A.1, pp. A-3–A-4): regla de Cramer de 3 × 3.

Sistema de tres ecuaciones con un solo término independiente no nulo, en la forma matricial del libro:
25x1 − 5x2 − 20x3 = 50, −5x1 + 10x2 − 4x3 = 0, −5x1 − 4x2 + 9x3 = 0. Por la regla de Cramer (A.5), cada incógnita
es xk = Δk/Δ, con Δk el determinante de A con la columna k reemplazada por b. El libro calcula los determinantes con
la regla de las diagonales (A.11); aquí los calcula NumPy, por eliminación.

Respuesta del libro: Δ = 125, Δ1 = 3700, Δ2 = 3250, Δ3 = 3500; x1 = 29.6, x2 = 26, x3 = 28.
"""

import sys

import numpy as np

# fmt: off
A = np.array([[25.0, -5.0, -20.0],
              [-5.0, 10.0,  -4.0],
              [-5.0, -4.0,   9.0]])
b = np.array([50.0, 0.0, 0.0])
# fmt: on


def resolver():
    """Los determinantes y las incógnitas (números puros: el sistema no tiene unidades)."""
    delta = np.linalg.det(A)
    resultado = {'Δ': delta}
    deltas = []
    for k in range(len(b)):
        Ak = A.copy()
        Ak[:, k] = b  # columna k reemplazada por b
        deltas.append(np.linalg.det(Ak))
        resultado[f'Δ{k + 1}'] = deltas[-1]
    for k, delta_k in enumerate(deltas):
        resultado[f'x{k + 1}'] = delta_k / delta
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Δ y ⁻¹, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

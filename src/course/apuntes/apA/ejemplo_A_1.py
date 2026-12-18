"""Ejemplo A.1 (Alexander y Sadiku, 3.ª ed., apéndice A, sección A.1, pp. A-2–A-3): regla de Cramer de 2 × 2.

Sistema 4x1 − 3x2 = 17, −3x1 + 5x2 = −21, en forma matricial A·x = b. Por la regla de Cramer (A.5), cada incógnita
es xk = Δk/Δ, con Δ el determinante de A y Δk el de la matriz que resulta de reemplazar la columna k de A por b.

Respuesta del libro: Δ = 11, Δ1 = 22, Δ2 = −33; x1 = 2, x2 = −3.
"""

import sys

import numpy as np

# fmt: off
A = np.array([[4.0, -3.0],
              [-3.0, 5.0]])
b = np.array([17.0, -21.0])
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

"""Ejemplo A.3 (Alexander y Sadiku, 3.ª ed., apéndice A, sección A.2, pp. A-6–A-7): inversión de una matriz de 2 × 2.

Sistema 2x1 + 10x2 = 2, −x1 + 3x2 = 7, en forma matricial A·x = b, que se resuelve como x = A⁻¹·b (A.13). Para
2 × 2, la inversa (A.23) intercambia los elementos de la diagonal, cambia el signo de los otros dos y divide por el
determinante; aquí la calcula NumPy, y se imprime elemento por elemento.

Respuesta del libro: |A| = 16, A⁻¹ = (1/16)·[3 −10; 1 2]; x1 = −4, x2 = 1.
"""

import sys

import numpy as np

# fmt: off
A = np.array([[2.0, 10.0],
              [-1.0, 3.0]])
b = np.array([2.0, 7.0])
# fmt: on


def resolver():
    """El determinante, la inversa y las incógnitas (números puros: el sistema no tiene unidades)."""
    A_inv = np.linalg.inv(A)
    x = A_inv @ b
    resultado = {'|A|': np.linalg.det(A)}
    for i in range(2):
        for j in range(2):
            resultado[f'A⁻¹ {i + 1}{j + 1}'] = A_inv[i, j]
    resultado.update({f'x{k + 1}': x[k] for k in range(2)})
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

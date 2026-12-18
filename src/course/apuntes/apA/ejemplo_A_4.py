"""Ejemplo A.4 (Alexander y Sadiku, 3.ª ed., apéndice A, sección A.2, pp. A-7–A-8): inversa de 3 × 3 por cofactores.

Sistema x1 + x2 + x3 = 5, −x1 + 2x2 = 9, 4x1 + x2 − x3 = −2, en forma matricial A·x = b. Como el libro, se calculan
los nueve cofactores cij = (−1)^(i+j)·Mij (A.17), con Mij el determinante de A sin el renglón i ni la columna j; el
determinante resulta del segundo renglón, el que tiene un cero (A.20), y x = (Cᵀ/|A|)·b (A.21). Como verificación, el
mismo sistema por eliminación gaussiana (numpy.linalg.solve, que factoriza A = LU).

Respuesta del libro: c11 = −2, c12 = −1, c13 = −9, c21 = 2, c22 = −5, c23 = 3, c31 = −2, c32 = −1, c33 = 3;
|A| = −12; x1 = −1, x2 = 4, x3 = 2.
"""

import sys

import numpy as np

# fmt: off
A = np.array([[1.0, 1.0,  1.0],
              [-1.0, 2.0, 0.0],
              [4.0, 1.0, -1.0]])
b = np.array([5.0, 9.0, -2.0])
# fmt: on


def cofactores(a):
    """Matriz de los cofactores: cada uno, el menor (determinante sin el renglón i y la columna j) con su signo."""
    n = a.shape[0]
    c = np.zeros_like(a)
    for i in range(n):
        for j in range(n):
            menor = np.delete(np.delete(a, i, axis=0), j, axis=1)
            c[i, j] = (-1) ** (i + j) * np.linalg.det(menor)
    return c


def resolver():
    """Cofactores, determinante e incógnitas, por la adjunta y por eliminación (números puros)."""
    C = cofactores(A)
    det_A = A[1] @ C[1]  # desarrollo por el segundo renglón, ecuación (A.20)
    x = C.T @ b / det_A  # adj A = Cᵀ y A⁻¹ = adj A / |A|, ecuación (A.21)
    x_eliminacion = np.linalg.solve(A, b)
    resultado = {f'c{i + 1}{j + 1}': C[i, j] for i in range(3) for j in range(3)}
    resultado['|A|'] = det_A
    resultado.update({f'x{k + 1}': x[k] for k in range(3)})
    resultado.update({f'x{k + 1} por eliminación': x_eliminacion[k] for k in range(3)})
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

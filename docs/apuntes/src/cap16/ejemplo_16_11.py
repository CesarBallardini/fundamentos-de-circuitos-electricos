"""Ejemplo 16.11 (Alexander y Sadiku, 3.ª ed., sección 16.5, p. 734): modelo de estado con dos entradas y dos salidas.

La fuente vs entrega i1 por 1 Ω al nodo 1, del que baja un inductor de 1/6 H (corriente i); un resistor de 2 Ω
(tensión vo) va al nodo 2, del que baja un capacitor de 1/3 F (tensión v) y sale, por 3 Ω, la corriente io hacia
la fuente vi. Estado x = [v, i], entradas z = [vs, vi], salidas y = [vo, io]. La LCK en el nodo 1 da
V1 = (vs/R1 + v/R2 − i)/(1/R1 + 1/R2); luego vo = V1 − v, io = (v − vi)/R3, C·dv/dt = vo/R2 − io y L·di/dt = V1.
Cada magnitud se escribe como una fila de coeficientes sobre [v, i, vs, vi], y las filas forman A, B, C y D.

Respuesta del libro: A = [−2 −1; 2 −4], B = [1 1; 4 0], C = [−2/3 −2/3; 1/3 0], D = [2/3 0; 0 −1/3].
"""

import sys

import numpy as np


def matriz_texto(m):
    """Texto de una matriz, fila por fila: [[−4, 4], [−2, 0]] da «[-4 4; -2 0]»."""
    filas = np.atleast_2d(np.asarray(m, dtype=float))
    return '[' + '; '.join(' '.join(f'{round(x, 9) + 0.0:g}' for x in fila) for fila in filas) + ']'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1, R2, R3, L, Cap = 1.0, 2.0, 3.0, 1.0 / 6.0, 1.0 / 3.0
    v, i, vs, vi = np.eye(4)  # coeficientes sobre [v, i, vs, vi]
    v1 = (vs / R1 + v / R2 - i) / (1.0 / R1 + 1.0 / R2)  # LCK en el nodo 1
    vo = v1 - v
    io = (v - vi) / R3
    dv = (vo / R2 - io) / Cap
    di = v1 / L
    A, B = np.array([dv[:2], di[:2]]), np.array([dv[2:], di[2:]])
    C, D = np.array([vo[:2], io[:2]]), np.array([vo[2:], io[2:]])
    return {
        'A': matriz_texto(A),
        'B': matriz_texto(B),
        'C': matriz_texto(C),
        'D': matriz_texto(D),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 1.6 (Alexander y Sadiku, 3.ª ed., sección 1.3): corriente a partir de una carga trapezoidal.

Figura 1.23: la carga sube linealmente de 0 a 80 mC entre 0 y 2 ms, se mantiene en 80 mC hasta 8 ms y baja
linealmente a 0 en 12 ms. La corriente i = dq/dt es la pendiente del tramo que contiene cada instante.
"""

import sys

T = [0.0, 2e-3, 8e-3, 12e-3]  # quiebres de q(t), s
Q = [0.0, 80e-3, 80e-3, 0.0]  # carga en cada quiebre, C


def pendiente(t):
    """dq/dt en el instante t: la pendiente del tramo recto que lo contiene (A)."""
    k = next(j for j in range(len(T) - 1) if T[j] <= t < T[j + 1])
    return (Q[k + 1] - Q[k]) / (T[k + 1] - T[k])


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) i(1 ms) [A]': pendiente(1e-3),
        'b) i(6 ms) [A]': pendiente(6e-3),
        'c) i(10 ms) [A]': pendiente(10e-3),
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

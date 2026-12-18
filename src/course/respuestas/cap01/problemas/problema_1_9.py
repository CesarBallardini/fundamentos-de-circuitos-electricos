"""Problema 1.9 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga acumulada en 1, 3 y 5 s.

Figura 1.26: i = 10 A entre 0 y 1 s, baja linealmente a 5 A en 2 s, se mantiene en 5 A hasta 4 s y baja a 0 en
5 s. La carga hasta cada instante es q(t) = ∫₀ᵗ i dτ, el área bajo la curva poligonal hasta t.
"""

import sys

import numpy as np

T = [0.0, 1.0, 2.0, 4.0, 5.0]  # quiebres de i(t), s
I_T = [10.0, 10.0, 5.0, 5.0, 0.0]  # corriente en cada quiebre, A


def carga_hasta(t):
    """Área bajo i(t) entre 0 y t (C): trapecios entre los quiebres anteriores a t y el propio t."""
    tiempos = [x for x in T if x < t] + [t]
    return float(np.trapezoid(np.interp(tiempos, T, I_T), tiempos))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'a) q(1 s) [C]': carga_hasta(1.0), 'b) q(3 s) [C]': carga_hasta(3.0), 'c) q(5 s) [C]': carga_hasta(5.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

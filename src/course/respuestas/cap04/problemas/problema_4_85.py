"""Problema 4.85 (Alexander y Sadiku, 3.ª ed., sección 4.10): red lineal medida con dos cargas.

Una red lineal da 6 V sobre 10 kΩ y 12 V sobre 30 kΩ. En cada medición v = VTh·R/(R + RTh), es decir
VTh − (v/R)·RTh = v: un sistema lineal 2×2 en VTh y RTh. Luego, con 20 kΩ, un divisor de tensión.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # fmt: off
    A = np.array([[1.0, -6.0 / 10e3],    # VTh − (v/R)·RTh = v, con 10 kΩ
                  [1.0, -12.0 / 30e3]])  # y con 30 kΩ
    # fmt: on
    vth, rth = (float(x) for x in np.linalg.solve(A, np.array([6.0, 12.0])))
    return {
        'a) VTh [V]': vth,
        'a) RTh [kΩ]': rth / 1e3,
        'b) Vab con 20 kΩ [V]': vth * 20e3 / (20e3 + rth),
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

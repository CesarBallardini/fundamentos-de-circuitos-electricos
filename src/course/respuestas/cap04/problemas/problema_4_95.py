"""Problema 4.95 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): voltímetro de 20 kΩ/V en dos escalas.

Un voltímetro de 20 kΩ/V lee 4 V en la escala de 10 V (200 kΩ) y 5 V en la de 50 V (1 MΩ). Con
v = VTh·Rm/(Rm + RTh), o VTh − (v/Rm)·RTh = v, las dos escalas dan un sistema lineal 2×2.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # fmt: off
    A = np.array([[1.0, -4.0 / 200e3],  # VTh − (v/Rm)·RTh = v, escala de 10 V
                  [1.0, -5.0 / 1e6]])   # y escala de 50 V
    # fmt: on
    vth, rth = (float(x) for x in np.linalg.solve(A, np.array([4.0, 5.0])))
    return {'VTh [V]': vth, 'RTh [kΩ]': rth / 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 11.8 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia del resistor de 40 Ω.

Fasores de pico. La fuente de 6∠0° A entra al nodo a, del que bajan j10 Ω y sale −j20 Ω hacia el nodo b (con
la corriente Io); en b, la fuente controlada 0.5Io inyecta corriente y baja el resistor de 40 Ω. Nodal en a y b
con Io = (Va − Vb)/(−j20); P = ½|Vb|²/40.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ZL, ZC = 10j, 1 / (1j * 0.05)  # Ω: j10 y −j20
    # Incógnitas [Va, Vb]. LCK en a: 6 = Va/ZL + Io; en b: Io + 0.5Io = Vb/40, con Io = (Va − Vb)/ZC.
    # fmt: off
    Y = np.array([
        [1 / ZL + 1 / ZC, -1 / ZC],
        [-1.5 / ZC,        1.5 / ZC + 1 / 40],
    ])
    # fmt: on
    Va, Vb = np.linalg.solve(Y, np.array([6, 0]))
    return {'P 40 Ω [W]': 0.5 * abs(Vb) ** 2 / 40}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

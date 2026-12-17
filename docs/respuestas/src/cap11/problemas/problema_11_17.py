"""Problema 11.17 (Alexander y Sadiku, 3.ª ed., sección 11.3): carga en la diagonal de un puente.

Fasores de pico. Puente con −j10 Ω de izquierda (l) a arriba (t), 30 Ω de arriba a derecha (r), 40 Ω de
izquierda a abajo (0) y j20 Ω de derecha a abajo; la fuente de 5∠90° A está orientada de abajo hacia arriba y la carga
va en la diagonal horizontal, entre l y r. Nodal en l, t y r: con la fuente, VTh = Vl − Vr; sin ella y con 1 A
que entra por l y sale por r, ZTh = Vl − Vr. Su parte imaginaria es nula salvo un residuo de redondeo (~1e-15), que
se redondea para que la salida sea la misma en cualquier máquina.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ZC, ZL = 1 / (1j * 0.1), 20j  # Ω: −j10 y j20
    # Incógnitas [Vl, Vt, Vr]
    # fmt: off
    Y = np.array([
        [1 / ZC + 1 / 40, -1 / ZC,          0],
        [-1 / ZC,          1 / ZC + 1 / 30, -1 / 30],
        [0,               -1 / 30,           1 / 30 + 1 / ZL],
    ])
    # fmt: on
    v = np.linalg.solve(Y, np.array([0, 5j, 0]))
    VTh = v[0] - v[2]
    v = np.linalg.solve(Y, np.array([1, 0, -1]))
    ZTh = complex(round((v[0] - v[2]).real, 9) + 0.0, round((v[0] - v[2]).imag, 9) + 0.0)  # quita el residuo
    return {
        'ZTh [Ω]': ZTh,
        'ZL [Ω]': complex(ZTh.real, 0.0 - ZTh.imag),  # el conjugado, sin un «−0j»
        'Pmáx [W]': abs(VTh) ** 2 / (8 * ZTh.real),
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

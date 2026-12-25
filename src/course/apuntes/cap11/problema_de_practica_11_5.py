"""Problema de práctica 11.5 (Alexander y Sadiku, 3.ª ed., sección 11.3, p. 466): carga de máxima potencia.

Figura 11.10 (fasores de pico): un resistor de 8 Ω baja del nodo a; de a, un capacitor de −j4 Ω hasta el nodo b, al
que entra la fuente de 2 A (flecha hacia arriba); de b, un inductor de j10 Ω hasta el nodo c, del que bajan un
resistor de 5 Ω y la carga ZL.

Planteo: equivalente de Thevenin en c. Con la fuente abierta, ZTh = 5 ∥ (j10 − j4 + 8); sin carga, la fuente de
2 A se reparte entre (8 − j4) y (j10 + 5) y VTh es la tensión del resistor de 5 Ω. ZL = ZTh* y Pmáx = |VTh|²/(8RTh).
Comprobación: el circuito completo con la carga encontrada (análisis nodal) da la misma potencia en ZL.

Respuesta del libro: ZL = 3.415 − j0.7317 Ω, Pmáx = 1.429 W.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is = 2.0  # A, pico
    Za, Zab, Zbc, Zc = 8.0, -4j, 10j, 5.0  # Ω
    Zth = 1 / (1 / Zc + 1 / (Zbc + Zab + Za))
    Zb = 1 / (1 / (Zab + Za) + 1 / (Zbc + Zc))  # lo que ve la fuente sin carga
    Vth = Is * Zb * Zc / (Zbc + Zc)
    ZL = Zth.conjugate()
    # Comprobación: nodos a, b, c del circuito completo con ZL.
    # fmt: off
    Y = np.array([[1 / Za + 1 / Zab,  -1 / Zab,               0],
                  [-1 / Zab,           1 / Zab + 1 / Zbc,     -1 / Zbc],
                  [0,                  -1 / Zbc,               1 / Zbc + 1 / Zc + 1 / ZL]])
    # fmt: on
    Vc = np.linalg.solve(Y, np.array([0, Is, 0]))[2]
    return {
        'Zth [Ω]': complex(Zth),
        'Vth [V]': complex(Vth),
        'ZL [Ω]': complex(ZL),
        'Pmáx [W]': abs(Vth) ** 2 / (8 * Zth.real),
        'P en ZL [W]': float(0.5 * abs(Vc / ZL) ** 2 * ZL.real),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

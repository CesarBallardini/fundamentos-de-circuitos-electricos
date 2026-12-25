"""Problema de práctica 11.8 (Alexander y Sadiku, 3.ª ed., sección 11.4, p. 470): senoide rectificada en onda completa.

Figura 11.17: v(t) = |8 sen t| V, de período T = π. Vrms² = (1/π)∫₀^π 64 sen²t dt = 64/2 = 32 V², la misma que la
senoide sin rectificar, porque el cuadrado no distingue el signo; P = Vrms²/6 Ω. Comprobación: integración numérica
por la regla del trapecio.

Respuesta del libro: Vrms = 5.657 V, P = 5.334 W.
"""

import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vm, R = 8.0, 6.0  # V, Ω
    Vrms = Vm / math.sqrt(2)
    t = np.linspace(0, math.pi, 200_001)
    v2 = (Vm * np.sin(t)) ** 2
    integral = float(np.sum((v2[1:] + v2[:-1]) / 2 * np.diff(t)))
    return {
        'Vrms [V]': Vrms,
        'P 6 Ω [W]': Vrms**2 / R,
        'Vrms numérico [V]': math.sqrt(integral / math.pi),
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

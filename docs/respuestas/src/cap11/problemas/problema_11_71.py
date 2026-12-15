"""Problema 11.71 (Alexander y Sadiku, 3.ª ed., sección 11.8): tres cargas: impedancia, fp y corriente.

120∠0° V rms sobre tres cargas: 60 kVAR con fp 0.85 atrasado (P = Q/tan θ), 90 kW y 50 kVAR adelantados,
y 100 kW con fp 1. S = Σ Sk; Zeq = Vrms²/S*; fp = P/|S|; I = (S/V)*.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V = 120.0  # V rms
    S = complex(60e3 / math.tan(math.acos(0.85)), 60e3) + complex(90e3, -50e3) + complex(100e3, 0)
    return {
        'S total [VA]': S,
        'a) Zeq [Ω]': V**2 / S.conjugate(),
        'b) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
        'c) I rms [A]': (S / V).conjugate(),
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

"""Problema 11.48 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia compleja de cargas dadas por dos datos.

a) P = 269 W, Q = 150 VAR capacitiva; b) |Q| = 2000 VAR con fp 0.9 adelantado: P = |Q|/tan θ; c) |S| = 600 VA,
Q = 450 VAR inductiva: P = √(S² − Q²); d) 220 V rms, P = 1 kW y |Z| = 40 Ω inductiva: |S| = Vrms²/|Z| y
Q = √(S² − P²). S = P + jQ, con Q < 0 si la carga es capacitiva o adelantada.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    theta_b = math.acos(0.9)
    S_d = 220**2 / 40
    return {
        'a) S [VA]': complex(269, -150),
        'b) S [VA]': complex(2000 / math.tan(theta_b), -2000),
        'c) S [VA]': complex(math.sqrt(600**2 - 450**2), 450),
        'd) S [VA]': complex(1000, math.sqrt(S_d**2 - 1000**2)),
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

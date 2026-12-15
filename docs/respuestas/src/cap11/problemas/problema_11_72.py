"""Problema 11.72 (Alexander y Sadiku, 3.ª ed., sección 11.8): dos cargas en paralelo y la corrección del conjunto.

Dos cargas en paralelo a 120 V rms y 60 Hz toman juntas 2.4 kW con fp 0.8 atrasado; una de ellas, 1.5 kW con
fp 0.707 atrasado. S2 = S − S1. Para llevar el conjunto a fp 0.9 atrasado, el elemento en paralelo es un
capacitor con Qc = P(tan θ1 − tan θ2) y C = Qc/(ωVrms²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S = complex(2400, 2400 * math.tan(math.acos(0.8)))
    S1 = complex(1500, 1500 * math.tan(math.acos(0.707)))
    S2 = S - S1
    Qc = 2400 * (math.tan(math.acos(0.8)) - math.tan(math.acos(0.9)))
    return {
        'a) S2 [VA]': S2,
        'a) fp2': S2.real / abs(S2),
        'fp2 es': 'adelantado' if S2.imag < 0 else 'atrasado',
        'b) Qc [VAR]': Qc,
        'b) C [F]': Qc / (2 * math.pi * 60 * 120**2),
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

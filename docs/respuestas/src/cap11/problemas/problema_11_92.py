"""Problema 11.92 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): planta con motor, capacitor y alumbrado.

Alimentación monofásica de 550 V eficaces: un motor de 60 kW con fp 0.75 inductivo, un capacitor de 20 kVAR y
alumbrado de 20 kW. S = Σ Sk; fp = P/|S|; I = |S|/V.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S = complex(60e3, 60e3 * math.tan(math.acos(0.75))) + complex(0, -20e3) + complex(20e3, 0)
    return {
        'a) Q [VAR]': S.imag,
        'a) |S| [VA]': abs(S),
        'b) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
        'c) I [A]': abs(S) / 550,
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

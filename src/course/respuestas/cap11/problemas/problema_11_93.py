"""Problema 11.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia y fp de una fábrica.

Un motor de 5 hp con fp 0.8 atrasado (los hp se toman como potencia eléctrica, 745.7 W cada uno), un calefactor
de 1.2 kW, diez lámparas de 120 W y un motor síncrono de 1.6 kVAR con fp 0.6 adelantado (P = |Q|/tan θ = 1.2 kW).
S = Σ Sk; fp = P/|S|.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    P_motor = 5 * 745.7  # W
    S = (
        complex(P_motor, P_motor * math.tan(math.acos(0.8)))
        + complex(1200, 0)
        + complex(10 * 120, 0)
        + complex(1600 / math.tan(math.acos(0.6)), -1600)
    )
    return {
        'a) P [W]': S.real,
        'a) Q [VAR]': S.imag,
        'b) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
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

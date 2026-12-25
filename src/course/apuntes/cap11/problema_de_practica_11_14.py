"""Problema de práctica 11.14 (Alexander y Sadiku, 3.ª ed., sección 11.7, p. 480): dos cargas en paralelo.

Carga 1: 2 kW con fp 0.75 adelantado (Q1 < 0); carga 2: 4 kW con fp 0.95 atrasado (Q2 > 0). Qk = ±Pk tan(cos⁻¹fp);
la potencia compleja que entrega la fuente es S1 + S2, y el fp del conjunto es P/|S|. Comprobación: las potencias
aparentes no se suman (2.667 + 4.211 kVA > |S|).

Respuesta del libro: fp = 0.9972 adelantado, S = 6 − j0.4495 kVA.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    S1 = complex(2, -2 * math.tan(math.acos(0.75)))  # kVA, adelantado
    S2 = complex(4, 4 * math.tan(math.acos(0.95)))  # kVA, atrasado
    S = S1 + S2
    return {
        'S1 [kVA]': S1,
        'S2 [kVA]': S2,
        'S [kVA]': S,
        'fp': S.real / abs(S),
        'fp es': 'atrasado' if S.imag > 0 else 'adelantado',
        '|S| [kVA]': abs(S),
        '|S1| + |S2| [kVA]': abs(S1) + abs(S2),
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

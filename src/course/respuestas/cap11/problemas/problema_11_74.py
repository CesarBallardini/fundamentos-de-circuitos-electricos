"""Problema 11.74 (Alexander y Sadiku, 3.ª ed., sección 11.8): fp de dos cargas y capacitor para fp unitario.

120 V rms y 60 Hz sobre 24 kW con fp 0.8 y 40 kW con fp 0.95, ambos atrasados. S = S1 + S2; fp = P/|S|;
para fp unitario, C = Q/(ωVrms²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S = complex(24e3, 24e3 * math.tan(math.acos(0.8))) + complex(40e3, 40e3 * math.tan(math.acos(0.95)))
    return {
        'a) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
        'b) C [F]': S.imag / (2 * math.pi * 60 * 120**2),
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

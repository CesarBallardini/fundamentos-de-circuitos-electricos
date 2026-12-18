"""Problema 11.60 (Alexander y Sadiku, 3.ª ed., sección 11.7): tensión de una fuente de corriente con dos cargas.

Una fuente de 6∠0° A rms alimenta dos cargas en paralelo: 20 kW con fp 0.8 y 16 kW con fp 0.9, ambas
atrasadas. S = S1 + S2 = Vo I*, con I = 6∠0°: Vo = S/6.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S = complex(20e3, 20e3 * math.tan(math.acos(0.8))) + complex(16e3, 16e3 * math.tan(math.acos(0.9)))
    return {
        'Vo rms [V]': S / 6.0,
        'fp': S.real / abs(S),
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

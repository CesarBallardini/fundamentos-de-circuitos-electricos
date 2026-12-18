"""Problema 11.52 (Alexander y Sadiku, 3.ª ed., sección 11.6): tres cargas en una alimentación.

Tres cargas con 120∠45° V rms: A, 2 kW con fp 0.8 atrasado; B, 3 kVA con fp 0.4 adelantado; C, 1 kW y 500 VAR
inductivos. La potencia compleja se conserva sea cual sea la conexión: S = SA + SB + SC; fp = P/|S|; la
corriente de la fuente es I = (S/V)*.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    SA = complex(2000, 2000 * math.tan(math.acos(0.8)))
    SB = cmath.rect(3000, -math.acos(0.4))  # adelantado: Q < 0
    SC = complex(1000, 500)
    S = SA + SB + SC
    V = cmath.rect(120, math.radians(45))
    return {
        'S total [VA]': S,
        'a) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
        'b) I rms [A]': (S / V).conjugate(),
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

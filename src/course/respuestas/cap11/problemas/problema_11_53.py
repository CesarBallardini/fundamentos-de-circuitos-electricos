"""Problema 11.53 (Alexander y Sadiku, 3.ª ed., sección 11.6): tres cargas en una alimentación.

Tres cargas con 120∠30° V: A, 4 kVA con fp 0.8 adelantado; B, 2.4 kVA con fp 0.6 atrasado; C, 1 kW y
500 VAR inductivos. S = SA + SB + SC. El enunciado no indica si el fasor es de pico o eficaz: con fasor eficaz,
I = (S/V)*; con fasor de pico, como las cargas fijan las mismas potencias, I = (2S/V)*, el doble.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    SA = cmath.rect(4000, -math.acos(0.8))  # adelantado: Q < 0
    SB = cmath.rect(2400, math.acos(0.6))
    SC = complex(1000, 500)
    S = SA + SB + SC
    V = cmath.rect(120, math.radians(30))
    return {
        'S total [VA]': S,
        'a) I rms [A]': (S / V).conjugate(),
        'con fasor de pico: a) I [A]': (2 * S / V).conjugate(),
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

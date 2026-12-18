"""Problema 11.83 (Alexander y Sadiku, 3.ª ed., sección 11.9): potencias a partir de fasores medidos.

En una carga se miden 210∠60° V y 8∠25° A. Un osciloscopio muestra amplitudes, así que los fasores se toman de
pico: S = ½V I*; fp = P/|S|.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S = 0.5 * cmath.rect(210, math.radians(60)) * cmath.rect(8, math.radians(25)).conjugate()
    return {
        'a) P [W]': S.real,
        'b) |S| [VA]': abs(S),
        'c) Q [VAR]': S.imag,
        'd) fp': S.real / abs(S),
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

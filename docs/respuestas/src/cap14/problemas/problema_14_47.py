"""Problema 14.47 (Alexander y Sadiku, 3.ª ed., sección 14.7): pasabajas RL.

L en serie y la salida en R: H = R/(R + jωL), que vale 1 en cd y 0 a frecuencia infinita: un pasabajas. |H| =
1/√2 donde ωL = R, así que ωc = R/L; con R = 10 kΩ y L = 2 mH, fc = ωc/2π. H(s) se escribe como texto.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L = 10e3, 2e-3
    return {'H(s)': r'$\frac{R}{R + sL}$', 'fc [Hz]': R / L / (2 * math.pi)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

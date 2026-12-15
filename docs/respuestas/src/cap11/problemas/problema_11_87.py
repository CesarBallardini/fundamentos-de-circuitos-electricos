"""Problema 11.87 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): R y fp de un circuito serie.

Un circuito serie de |Z| = 3 kΩ lleva 50 mA y tiene 80 V en su resistencia. R = VR/I y fp = R/|Z|.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 80 / 50e-3  # Ω
    return {'R [Ω]': R, 'fp': R / 3e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

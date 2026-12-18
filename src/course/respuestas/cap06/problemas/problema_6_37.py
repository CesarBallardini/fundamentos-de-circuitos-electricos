"""Problema 6.37 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión y energía de un inductor con corriente senoidal.

Inductor de 12 mH con i = 4 sen 100t A. v = L di/dt = 12 mH·400 cos 100t = 4.8 cos 100t V; en t = π/200 s la
corriente es máxima (4 A) y w = Li²/2.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 12e-3  # H
    Vm = L * 4 * 100  # V, amplitud de v = L di/dt
    i = 4 * math.sin(100 * math.pi / 200)  # A en t = π/200 s
    return {'v(t) [V]': f'${Vm:g}\\cos 100t$', 'w(π/200 s) [J]': 0.5 * L * i**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

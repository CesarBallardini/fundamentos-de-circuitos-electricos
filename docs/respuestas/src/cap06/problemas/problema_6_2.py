"""Problema 6.2 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión y corriente a partir de la energía.

Capacitor de 20 µF con energía w = 10 cos²(377t) J. De w = Cv²/2, v = ±√(2w/C) = ±1000 cos 377t V; se toma el
signo positivo y se deriva: i = C dv/dt = −C·377·1000 sen 377t.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 20e-6  # F
    Vm = math.sqrt(2 * 10.0 / C)  # V, amplitud de v
    Im = C * 377 * Vm  # A, amplitud de i = C dv/dt
    return {'v(t) [V]': f'${Vm:g}\\cos 377t$', 'i(t) [A]': f'$-{Im:g}\\sin 377t$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

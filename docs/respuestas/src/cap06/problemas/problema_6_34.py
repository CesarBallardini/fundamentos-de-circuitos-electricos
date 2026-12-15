"""Problema 6.34 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión y potencia de un inductor en t = 3 s.

Inductor de 10 mH con i = 6e^(−t/2) A. v = L di/dt = L·(−1/2)·i y p = v·i, en t = 3 s.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L, t = 10e-3, 3.0  # H, s
    i = 6 * math.exp(-t / 2)  # A
    v = L * (-0.5) * i  # V, L di/dt
    return {'v(3 s) [mV]': v * 1e3, 'p(3 s) [mW]': v * i * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

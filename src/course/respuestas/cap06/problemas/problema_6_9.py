"""Problema 6.9 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión y potencia de un capacitor en t = 2 s.

Capacitor de 0.5 F, descargado en t = 0, recorrido por i = 6(1 − e^(−t)) A. v(t) = (1/C)∫₀ᵗ i dτ (integral
numérica) y p = v·i en t = 2 s.
"""

import math
import sys

from scipy import integrate


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 0.5  # F

    def i(t):
        return 6 * (1 - math.exp(-t))  # A

    v2 = integrate.quad(i, 0.0, 2.0)[0] / C
    return {'v(2 s) [V]': v2, 'p(2 s) [W]': v2 * i(2.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

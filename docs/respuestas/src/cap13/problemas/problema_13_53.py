"""Problema 13.53 (Alexander y Sadiku, 3.ª ed., sección 13.5): máxima potencia con una fuente de corriente.

Fuente de 4∠0° A (eficaz) en paralelo con 5 Ω, 3 Ω en serie, ideal 1:n y carga de 200 Ω. El Thevenin
del primario es 20 V y 8 Ω; 200/n² = 8 da n = 5 y Pmáx = VTh²/(4RTh). Con n = 10 la reflejada es 2 Ω, I = 2 A y
P = I²·2.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    VTh, RTh = 4 * 5.0, 5.0 + 3.0
    I_n10 = VTh / (RTh + 200 / 10**2)
    return {'n': math.sqrt(200 / RTh), 'Pmáx [W]': VTh**2 / (4 * RTh), 'P con n = 10 [W]': I_n10**2 * 200 / 10**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

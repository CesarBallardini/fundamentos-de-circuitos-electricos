"""Problema 11.36 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de cuatro señales.

a) 10 A; b) 4 + 3 cos 5t V; c) 8 − 6 sen 2t A; d) 5 sen t + 4 cos t V. Una constante y una senoide (de otra
frecuencia: cero lo es) se suman en cuadratura, Xrms² = X0² + Xm²/2. En d) las dos senoides son de la misma
frecuencia y forman una sola de √(5² + 4²) de pico.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) Irms [A]': 10.0,
        'b) Vrms [V]': math.sqrt(4**2 + 3**2 / 2),
        'c) Irms [A]': math.sqrt(8**2 + 6**2 / 2),
        'd) Vrms [V]': math.hypot(5, 4) / math.sqrt(2),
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

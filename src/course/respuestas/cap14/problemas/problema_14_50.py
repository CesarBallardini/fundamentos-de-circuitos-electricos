"""Problema 14.50 (Alexander y Sadiku, 3.ª ed., sección 14.7): filtro RL con la salida en la bobina.

200 Ω en serie y la salida en 0.1 H: H = jωL/(R + jωL), que vale 0 en cd y 1 a frecuencia infinita: un
pasaaltas, con ωc = R/L y fc = ωc/2π.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L = 200.0, 0.1
    return {'tipo': 'pasaaltas', 'fc [Hz]': R / L / (2 * math.pi)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

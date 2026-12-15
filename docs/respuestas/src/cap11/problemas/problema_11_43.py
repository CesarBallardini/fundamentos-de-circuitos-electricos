"""Problema 11.43 (Alexander y Sadiku, 3.ª ed., sección 11.6): valor eficaz de una tensión con armónicas.

v = 5 + 3 cos(t + 10°) + cos(2t + 30°) V sobre 10 Ω. Componentes de distinta frecuencia se suman en
cuadratura: Vrms² = 5² + 3²/2 + 1²/2 = 30; P = Vrms²/R.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vrms = math.sqrt(5**2 + 3**2 / 2 + 1**2 / 2)
    return {'a) Vrms [V]': Vrms, 'b) P [W]': Vrms**2 / 10}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

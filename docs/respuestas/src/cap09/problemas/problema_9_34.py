"""Problema 9.34 (Alexander y Sadiku, 3.ª ed., sección 9.4): frecuencia que anula la salida.

Fuente 50 cos ωt V, resistor de 2 Ω y la salida vo sobre 5 mF en serie con 20 mH: vo es la tensión de la
rama LC serie, nula cuando jωL + 1/(jωC) = 0, es decir ω = 1/√(LC).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'ω [rad/s]': 1 / math.sqrt(20e-3 * 5e-3)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 2.20 (Alexander y Sadiku, 3.ª ed., sección 2.4): una fuente controlada por la corriente de la malla.

Figura 2.84: una fuente de 36 V, un resistor de 4 Ω recorrido por io y una fuente de tensión controlada 5io
(+ arriba). LTK: 36 = 4io + 5io.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'io [A]': 36.0 / (4.0 + 5.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

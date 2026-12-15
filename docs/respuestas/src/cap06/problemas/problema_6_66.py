"""Problema 6.66 (Alexander y Sadiku, 3.ª ed., sección 6.5): tensión y corriente del mismo módulo.

Inductor de 20 mH cuya corriente y tensión tienen siempre el mismo módulo; i(0) = 2 A. L di/dt = ±i da
i = 2e^(±t/L); se toma la solución que decae (v = −i), la única que no crece sin límite sin una fuente.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 20e-3  # H
    return {'i(t) [A]': f'${2:g}e^{{-{1 / L:g}t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

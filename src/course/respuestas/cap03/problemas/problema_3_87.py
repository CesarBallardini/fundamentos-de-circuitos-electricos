"""Problema 3.87 (Alexander y Sadiku, 3.ª ed., sección 3.9): ganancia de un amplificador.

Figura 3.123: vs, 2 kΩ y 500 Ω (v1) a la entrada; a la salida, la fuente controlada 60v1 con el borne − arriba,
200 Ω y 400 Ω (vo). Con vs = 1 V, dos divisores: v1 = vs · 500/2500 y vo = −60v1 · 400/600.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vs = 1  # V
    v1 = vs * 500 / (2e3 + 500)  # divisor de entrada
    vo = -60 * v1 * 400 / (200 + 400)  # divisor de salida
    return {
        'vo/vs': vo / vs,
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

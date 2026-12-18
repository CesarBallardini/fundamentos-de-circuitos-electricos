"""Problema 3.59 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.30 por lazos.

El circuito del problema 3.30 (figura 3.79) por análisis de lazo, con la misma lectura de los cruces (sin
conexión): lazo A (100 V, 10 Ω, 20 Ω, 4vo), lazo B (40 Ω y 120 V, Io) y lazo C (2Io y 80 Ω). LTK en el lazo B:
40Io = 120; la fuente controlada fija la corriente del lazo C, 2Io, y vo = 80 · 2Io.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Io = 120 / 40  # LTK en el lazo B
    iC = 2 * Io  # la fuente controlada fija la corriente del lazo C
    vo = 80 * iC
    return {
        'vo [V]': vo,
        'Io [A]': Io,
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

"""Ejemplo 14.1 (Alexander y Sadiku, 3.ª ed., sección 14.2, pp. 615–616): respuesta en frecuencia de un pasabajas RC.

Figura 14.2: la fuente vs alimenta R en serie y la salida vo es la tensión del capacitor C. Por división de
tensión, H = (1/jωC)/(R + 1/jωC) = 1/(1 + jωRC) = 1/(1 + jω/ω0), con ω0 = 1/RC; el módulo y la fase dependen sólo
de ω/ω0. Se evalúan en ω = ω0 y en ω = 10ω0 (dos filas de la tabla 14.1).

Respuesta del libro: en ω0, H = 1/√2 = 0.71 y φ = −45°; en 10ω0, H = 0.1 y φ = −84° (tabla 14.1, dos cifras).
"""

import cmath
import math
import sys


def h(x):
    """H en función de x = ω/ω0."""
    return 1 / (1 + 1j * x)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'H en ω0': abs(h(1)),
        'φ en ω0 [°]': math.degrees(cmath.phase(h(1))),
        'H en 10ω0': abs(h(10)),
        'φ en 10ω0 [°]': math.degrees(cmath.phase(h(10))),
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

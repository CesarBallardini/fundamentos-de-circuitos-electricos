"""Problema de práctica 14.1 (Alexander y Sadiku, 3.ª ed., sección 14.2, p. 616): un pasaaltas RL.

Figura 14.4: la fuente vs alimenta R en serie y la salida vo es la tensión de la bobina L. Por división de
tensión, H = jωL/(R + jωL) = (jω/ω0)/(1 + jω/ω0), con ω0 = R/L; el módulo y la fase dependen sólo de ω/ω0. Se
evalúan en ω = ω0 y en ω = 10ω0.

Respuesta del libro: H = jωL/(R + jωL); la figura 14.5 muestra H = 0.707 y φ = 45° en ω0 = R/L.
"""

import cmath
import math
import sys


def h(x):
    """H en función de x = ω/ω0."""
    return 1j * x / (1 + 1j * x)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'H en ω0': abs(h(1)),
        'φ en ω0 [°]': math.degrees(cmath.phase(h(1))),
        'H en 10ω0': abs(h(10)),
        'φ en 10ω0 [°]': math.degrees(cmath.phase(h(10))),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()

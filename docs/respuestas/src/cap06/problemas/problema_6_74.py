"""Problema 6.74 (Alexander y Sadiku, 3.ª ed., sección 6.6): diferenciador con entrada triangular.

Diferenciador de la figura 6.91b) (C = 0.01 µF, R = 20 kΩ, RC = 0.2 ms) con la entrada triangular de la figura
6.91a): sube a 10 V en 1 s, baja a −10 V en 3 s y vuelve a 0 en 4 s. vo = −RC dvi/dt en cada tramo.
"""

import sys

import numpy as np


def numero(x):
    """Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico."""
    return f'{x:.4g}'.replace('-', '−')


def tramos(limites, valores, unidad_t='ms', escala_t=1e3):
    """Texto de una función constante por tramos: «20 en 0 < t < 2 ms; −20 en 2 < t < 6 ms»."""
    partes = []
    for t0, t1, v in zip(limites[:-1], limites[1:], valores, strict=True):
        partes.append(f'{numero(v)} en {numero(t0 * escala_t)} < t < {numero(t1 * escala_t)} {unidad_t}')
    return '; '.join(partes)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    RC = 20e3 * 0.01e-6  # s
    t = [0.0, 1.0, 3.0, 4.0]  # s
    vi = [0.0, 10.0, -10.0, 0.0]  # V
    vo = -RC * np.diff(vi) / np.diff(t) * 1e3  # mV en cada tramo
    return {'vo(t) [mV]': tramos(t, vo, 's', 1.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

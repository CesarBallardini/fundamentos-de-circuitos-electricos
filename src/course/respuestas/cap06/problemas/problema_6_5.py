"""Problema 6.5 (Alexander y Sadiku, 3.ª ed., sección 6.2): corriente de un capacitor con tensión triangular.

Capacitor de 4 µF con la tensión de la figura 6.45: sube de 0 a 10 V en 2 ms, baja a −10 V en 6 ms y vuelve a 0
en 8 ms. En cada tramo recto la corriente es C por la pendiente (±5000 V/s).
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
    t = [0.0, 2e-3, 6e-3, 8e-3]  # s
    v = [0.0, 10.0, -10.0, 0.0]  # V
    i = 4e-6 * np.diff(v) / np.diff(t) * 1e3  # mA en cada tramo
    return {'i(t) [mA]': tramos(t, i)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

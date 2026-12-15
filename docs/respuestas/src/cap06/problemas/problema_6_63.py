"""Problema 6.63 (Alexander y Sadiku, 3.ª ed., sección 6.5): un inductor alimentado por dos fuentes de corriente.

Figura 6.85: dos fuentes de corriente (i1 e i2) alimentan juntas un inductor de 2 H (vo). i1 es un triángulo de 3 A
de pico en 3 s; i2 sube a 4 A en 2 s, cae a 0, vale 0 hasta 4 s, salta a 4 A y baja a 0 en 6 s. El inductor lleva
i1 + i2 y vo = 2 d(i1 + i2)/dt por tramos; cada salto Δi de la corriente da un impulso L·Δi en la tensión.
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
    L = 2.0  # H
    t = np.array([0.0, 2.0, 3.0, 4.0, 6.0])  # s
    i1 = np.interp(t, [0.0, 3.0, 6.0], [0.0, 3.0, 0.0])  # A, triángulo continuo
    i2_inicio = np.array([0.0, 0.0, 0.0, 4.0])  # A al empezar cada tramo
    i2_fin = np.array([4.0, 0.0, 0.0, 0.0])  # A al terminar cada tramo
    v = L * (np.diff(i1) + i2_fin - i2_inicio) / np.diff(t)  # V en cada tramo
    saltos = i2_inicio[1:] - i2_fin[:-1]  # A, saltos de i2 en t = 2, 3 y 4 s
    impulsos = '; '.join(
        f'{L * d:+.4g} en t = {numero(tk)} s'.replace('-', '−') for tk, d in zip(t[1:-1], saltos, strict=True) if d
    )
    return {'vo(t) [V]': tramos(t, v, 's', 1.0), 'impulsos [V·s]': impulsos}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

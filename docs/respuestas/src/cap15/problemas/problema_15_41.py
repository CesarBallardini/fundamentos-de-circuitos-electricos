"""Problema 15.41 (Alexander y Sadiku, 3.ª ed., sección 15.5): convolución de un pulso con una señal de tres tramos.

Figura 15.36: x(t) = 2 entre 0 y 6 s; y(t) = 4 entre 0 y 2 s, −4 entre 2 y 6 s y 4 entre 6 y 8 s. z = x ∗ y por la
integral de convolución, calculada numéricamente en t = 2, 4, …, 14 s. Por Laplace,
Z = X·Y = 8(1 − e^(−6s))(1 − 2e^(−2s) + 2e^(−6s) − e^(−8s))/s²: una suma de rampas retardadas, la respuesta en texto.
z(t) es lineal por tramos entre 0, 2, 6, 8, 12 y 14 s, y nula desde t = 14 s.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad


def senal_x(t):
    """Señal x(t) de la figura 15.36: 2 entre 0 y 6 s."""
    return 2.0 * ((t >= 0) & (t < 6))


def senal_y(t):
    """Señal y(t) de la figura 15.36: 4 entre 0 y 2 s, −4 entre 2 y 6 s, 4 entre 6 y 8 s."""
    return 4.0 * ((t >= 0) & (t < 2)) - 4.0 * ((t >= 2) & (t < 6)) + 4.0 * ((t >= 6) & (t < 8))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'z(t)': (
            r'$8t\,u(t) - 16(t - 2)\,u(t - 2) + 8(t - 6)\,u(t - 6) '
            r'+ 8(t - 8)\,u(t - 8) - 16(t - 12)\,u(t - 12) + 8(t - 14)\,u(t - 14)$'
        ),
        'z(t) en t = 2, 4, 6, 8, 10, 12, 14 s': [
            convolucion(senal_x, senal_y, t, (6,), (2, 6, 8), 0, 0) for t in range(2, 15, 2)
        ],
    }


def comprobar():
    """La misma convolución con las funciones en el otro orden (la convolución es conmutativa)."""
    return {
        'z(t) en t = 2, 4, 6, 8, 10, 12, 14 s por la convolución en el otro orden': [
            convolucion(senal_y, senal_x, t, (2, 6, 8), (6,), 0, 0) for t in range(2, 15, 2)
        ],
    }


def convolucion(x, h, t, cortes_x=(), cortes_h=(), inicio_x=0.0, inicio_h=0.0):
    """(x ∗ h)(t) = ∫ x(λ)·h(t − λ) dλ, con λ desde el comienzo de x hasta t menos el comienzo de h.

    Se integra por tramos entre los saltos de x (cortes_x) y los de h(t − λ) (t menos cada uno de cortes_h).
    """
    a, b = inicio_x, t - inicio_h
    if b <= a:
        return 0.0
    puntos = sorted({a, b, *(c for c in cortes_x if a < c < b), *(t - c for c in cortes_h if a < t - c < b)})
    return sum(
        quad(lambda lam: x(lam) * h(t - lam), p, q, epsabs=1e-12, epsrel=1e-10, limit=200)[0]
        for p, q in itertools.pairwise(puntos)
    )


def numeros(valores):
    """Texto de uno o varios números: 6 cifras, complejos como a+bj y las partes de redondeo en cero."""
    lista = np.atleast_1d(np.asarray(valores, dtype=complex))
    cero = 1e-9 * float(np.abs(lista).max())  # menor que esto, relativo al mayor, es redondeo
    textos = []
    for z in lista:
        real = z.real if abs(z.real) > cero else 0.0
        imaginaria = z.imag if abs(z.imag) > cero else 0.0
        textos.append(f'{real + 0.0:.6g}' + (f'{imaginaria:+.6g}j' if imaginaria else ''))
    return ', '.join(textos)


def main():
    """Imprime cada magnitud, «nombre = valor unidad», y después las comprobaciones."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in {**resolver(), **comprobar()}.items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else numeros(valor)
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

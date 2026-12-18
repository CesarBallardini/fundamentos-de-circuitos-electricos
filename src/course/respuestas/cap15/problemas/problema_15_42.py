"""Problema 15.42 (Alexander y Sadiku, 3.ª ed., sección 15.5): convolución de un pulso de ancho 2 consigo mismo.

f(t) = u(t) − u(t − 2). f ∗ f por la integral de convolución, calculada numéricamente en t = 1, 2 y 3 s. Por
Laplace, (1 − e^(−2s))²/s² = (1 − 2e^(−2s) + e^(−4s))/s², tres rampas: un triángulo de base 0 a 4 s y altura 2.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad


def f(t):
    """El pulso u(t) − u(t − 2)."""
    return 1.0 * ((t >= 0) & (t < 2))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'f(t) ∗ f(t)': r'$t\,u(t) - 2(t - 2)\,u(t - 2) + (t - 4)\,u(t - 4)$',
        'f ∗ f en t = 1, 2, 3 s': [convolucion(f, f, t, (2,), (2,), 0, 0) for t in (1, 2, 3)],
    }


def comprobar():
    """La misma convolución con las funciones en el otro orden (la convolución es conmutativa)."""
    return {
        'f ∗ f en t = 1, 2, 3 s por la convolución en el otro orden': [
            convolucion(f, f, t, (2,), (2,), 0, 0) for t in (1, 2, 3)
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

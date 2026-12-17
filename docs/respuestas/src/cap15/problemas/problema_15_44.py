"""Problema 15.44 (Alexander y Sadiku, 3.ª ed., sección 15.5): dos convoluciones de señales por tramos.

a) Pulso unitario entre 0 y 1 s con h = 1 entre 0 y 1 s y −1 entre 1 y 2 s; b) f1 = t entre 0 y 1 s con f2 = 1
entre 2 y 5 s. La integral de convolución se calcula numéricamente; las respuestas en texto resultan del producto de
transformadas: a) (1 − e^(−s))³/s², triángulos de signo alterno entre 0 y 3 s; b)
[1 − (1 + s)e^(−s)]·(e^(−2s) − e^(−5s))/s³, entre 2 y 6 s.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad


def pulso(t):
    """Inciso a): pulso unitario entre 0 y 1 s."""
    return 1.0 * ((t >= 0) & (t < 1))


def h(t):
    """Inciso a): 1 entre 0 y 1 s, −1 entre 1 y 2 s."""
    return 1.0 * ((t >= 0) & (t < 1)) - 1.0 * ((t >= 1) & (t < 2))


def f1(t):
    """Inciso b): t entre 0 y 1 s."""
    return t * ((t >= 0) & (t < 1))


def f2(t):
    """Inciso b): 1 entre 2 y 5 s."""
    return 1.0 * ((t >= 2) & (t < 5))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) y(t)': r'$t\,u(t) - 3(t - 1)\,u(t - 1) + 3(t - 2)\,u(t - 2) - (t - 3)\,u(t - 3)$',
        'a) y en t = 0.5, 1.5, 2.5 s': [convolucion(pulso, h, t, (1,), (1, 2), 0, 0) for t in (0.5, 1.5, 2.5)],
        'b) y(t)': (
            r'$0.5(t - 2)^{2}\,u(t - 2) + [-(t - 3) - 0.5(t - 3)^{2}]\,u(t - 3) '
            r'- 0.5(t - 5)^{2}\,u(t - 5) + [(t - 6) + 0.5(t - 6)^{2}]\,u(t - 6)$'
        ),
        'b) y en t = 2.5, 4, 5.5 s': [convolucion(f1, f2, t, (1,), (5,), 0, 2) for t in (2.5, 4, 5.5)],
    }


def comprobar():
    """La misma convolución con las funciones en el otro orden (la convolución es conmutativa)."""
    return {
        'a) y en t = 0.5, 1.5, 2.5 s por la convolución en el otro orden': [
            convolucion(h, pulso, t, (1, 2), (1,), 0, 0) for t in (0.5, 1.5, 2.5)
        ],
        'b) y en t = 2.5, 4, 5.5 s por la convolución en el otro orden': [
            convolucion(f2, f1, t, (5,), (1,), 2, 0) for t in (2.5, 4, 5.5)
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

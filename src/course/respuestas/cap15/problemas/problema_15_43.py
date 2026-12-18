"""Problema 15.43 (Alexander y Sadiku, 3.ª ed., sección 15.5): tres convoluciones de la figura.

a) Pulso unitario entre 0 y 1 s con una rampa que sube de 0 a 1 en 1 s y queda en 1; b) u(t) con 2e^(−t)u(t);
c) pulso unitario entre −1 y 1 s (empieza antes del origen) con un triángulo de altura 1 entre 0 y 2 s. La integral
de convolución se calcula numéricamente en t = 0.5, 1.5 y 2.5 s; las respuestas en texto resultan del producto de
transformadas: a) (1 − e^(−s))²/s³, b) 2/(s(s + 1)), c) (e^(s) − e^(−s))(1 − e^(−s))²/s³ (en c, y va de −1 a 3 s).
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad


def pulso_a(t):
    """Inciso a): pulso unitario entre 0 y 1 s."""
    return 1.0 * ((t >= 0) & (t < 1))


def rampa(t):
    """Inciso a): t·u(t) − (t − 1)u(t − 1), sube de 0 a 1 y queda en 1."""
    return np.clip(t, 0.0, 1.0)


def escalon(t):
    """Inciso b): u(t)."""
    return 1.0 * (t >= 0)


def exponencial(t):
    """Inciso b): 2e^(−t)u(t)."""
    return 2 * np.exp(-t) * (t >= 0)


def pulso_c(t):
    """Inciso c): pulso unitario entre −1 y 1 s."""
    return 1.0 * ((t >= -1) & (t < 1))


def triangulo(t):
    """Inciso c): triángulo de altura 1 entre 0 y 2 s."""
    return np.clip(1 - abs(t - 1), 0.0, 1.0)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) y(t)': r'$0.5t^{2}\,u(t) - (t - 1)^{2}\,u(t - 1) + 0.5(t - 2)^{2}\,u(t - 2)$',
        'a) y en t = 0.5, 1.5, 2.5 s': [convolucion(pulso_a, rampa, t, (1,), (1,), 0, 0) for t in (0.5, 1.5, 2.5)],
        'b) y(t)': r'$2 - 2e^{-t}$',
        'b) y en t = 0.5, 1.5, 2.5 s': [convolucion(escalon, exponencial, t, (), (), 0, 0) for t in (0.5, 1.5, 2.5)],
        'c) y(t)': (
            r'$0.5(t + 1)^{2}\,u(t + 1) - t^{2}\,u(t) '
            r'+ (t - 2)^{2}\,u(t - 2) - 0.5(t - 3)^{2}\,u(t - 3)$'
        ),
        'c) y en t = 0.5, 1.5, 2.5 s': [
            convolucion(pulso_c, triangulo, t, (1,), (1,), -1, 0) for t in (0.5, 1.5, 2.5)
        ],
    }


def comprobar():
    """La misma convolución con las funciones en el otro orden (la convolución es conmutativa)."""
    return {
        'a) y en t = 0.5, 1.5, 2.5 s por la convolución en el otro orden': [
            convolucion(rampa, pulso_a, t, (1,), (1,), 0, 0) for t in (0.5, 1.5, 2.5)
        ],
        'b) y en t = 0.5, 1.5, 2.5 s por la convolución en el otro orden': [
            convolucion(exponencial, escalon, t, (), (), 0, 0) for t in (0.5, 1.5, 2.5)
        ],
        'c) y en t = 0.5, 1.5, 2.5 s por la convolución en el otro orden': [
            convolucion(triangulo, pulso_c, t, (1,), (1,), 0, -1) for t in (0.5, 1.5, 2.5)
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

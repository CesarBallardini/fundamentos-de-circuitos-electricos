"""Problema 15.8 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): escalones e impulsos retardados.

a) 2t·u(t − 4) = 2(t − 4)u(t − 4) + 8u(t − 4); b) 5cos t·δ(t − 2) = 5cos 2·δ(t − 2), por la propiedad de
selección; c) e^(−t)u(t − τ) = e^(−τ)·e^(−(t−τ))u(t − τ) (impreso «u(t − t)», se toma τ); d) sen 2t·u(t − τ),
desarrollando sen(2(t − τ) + 2τ). Se comprueba en s = 3, con τ = 1.5 s en c) y d).
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

TAU = 1.5  # s, valor de muestra de τ para la comprobación
# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    'a': (lambda t: 2 * t * (t >= 4), lambda s: (8 * s + 2) / s**2 * np.exp(-4 * s), [4], ()),
    'b': (lambda t: 0.0 * t, lambda s: 5 * np.cos(2) * np.exp(-2 * s), (), [(5 * np.cos(2), 0, 2.0)]),
    'c': (lambda t: np.exp(-t) * (t >= TAU), lambda s: np.exp(-TAU) * np.exp(-TAU * s) / (s + 1), [TAU], ()),
    'd': (
        lambda t: np.sin(2 * t) * (t >= TAU),
        lambda s: (2 * np.cos(2 * TAU) + s * np.sin(2 * TAU)) / (s**2 + 4) * np.exp(-TAU * s),
        [TAU],
        (),
    ),
}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(s)': r'$\frac{8s + 2}{s^{2}}e^{-4s}$',
        'b) F(s)': r'$5\cos 2\,e^{-2s} = -2.081e^{-2s}$',
        'c) F(s)': r'$\frac{e^{-\tau}e^{-\tau s}}{s + 1}$',
        'd) F(s)': r'$\frac{2\cos 2\tau + s\sin 2\tau}{s^{2} + 4}e^{-\tau s}$',
    }


def comprobar():
    """F(3) por la definición (la integral, calculada numéricamente) y por la fórmula de la respuesta."""
    resultado = {}
    for inciso, (f, F, cortes, impulsos) in PARES.items():
        resultado[f'{inciso}) F(3) por la definición'] = laplace(f, 3.0, cortes, impulsos)
        resultado[f'{inciso}) F(3) por la fórmula'] = F(3.0)
    return resultado


def laplace(f, s, cortes=(), impulsos=()):
    """∫ f(t)·e^(−st) dt desde 0⁻, más los impulsos (A, n, T) de f: A·δ^(n)(t − T) aporta A·s^n·e^(−sT).

    La integral va de 0 a 40 s por tramos entre los cortes (los saltos de f); la cola es despreciable.
    """
    puntos = sorted({0.0, 40.0, *(c for c in cortes if 0 < c < 40)})
    integral = sum(
        quad(lambda t: f(t) * np.exp(-s * t), a, b, epsabs=1e-12, epsrel=1e-10, limit=200)[0]
        for a, b in itertools.pairwise(puntos)
    )
    return integral + sum(a * s**n * np.exp(-s * t0) for a, n, t0 in impulsos)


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

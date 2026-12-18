"""Problema 15.9 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): rampa y exponencial retardadas, coseno y pulso.

a) (t − 4)u(t − 2) = (t − 2)u(t − 2) − 2u(t − 2); b) 2e^(−4t)u(t − 1) = 2e^(−4)·e^(−4(t−1))u(t − 1), con
2e^(−4) = 0.03663; c) 5cos(2t − 1) = 5(cos 2t·cos 1 + sen 2t·sen 1), en radianes; d) 6[u(t − 2) − u(t − 4)].
Desplazamiento en el tiempo, f(t − a)u(t − a) ⇔ e^(−as)F(s). Se comprueba en s = 3.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    'a': (lambda t: (t - 4) * (t >= 2), lambda s: (-2 * s + 1) / s**2 * np.exp(-2 * s), [2], ()),
    'b': (lambda t: 2 * np.exp(-4 * t) * (t >= 1), lambda s: 2 * np.exp(-4) / (s + 4) * np.exp(-s), [1], ()),
    'c': (lambda t: 5 * np.cos(2 * t - 1), lambda s: (5 * np.cos(1) * s + 10 * np.sin(1)) / (s**2 + 4), (), ()),
    'd': (lambda t: 6.0 * ((t >= 2) & (t < 4)), lambda s: 6 / s * np.exp(-2 * s) - 6 / s * np.exp(-4 * s), [2, 4], ()),
}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(s)': r'$\frac{-2s + 1}{s^{2}}e^{-2s}$',
        'b) F(s)': r'$\frac{0.03663}{s + 4}e^{-s}$',
        'c) F(s)': r'$\frac{2.702s + 8.415}{s^{2} + 4}$',
        'd) F(s)': r'$\frac{6}{s}e^{-2s} - \frac{6}{s}e^{-4s}$',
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

"""Problema 15.7 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): rampa, escalón, exponencial, seno y coseno.

a) 2t + 4, b) 4 + 3e^(−2t), c) 6sen 3t + 8cos 3t y d) e^(−2t)cosh 4t. Linealidad con t ⇔ 1/s², 1 ⇔ 1/s,
e^(−at) ⇔ 1/(s + a), sen y cos; en d), cosh 4t ⇔ s/(s² − 16) desplazada a s + 2 (vale para Re s > 2). Se comprueba
en s = 3.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    'a': (lambda t: 2 * t + 4, lambda s: (4 * s + 2) / s**2, (), ()),
    'b': (lambda t: 4 + 3 * np.exp(-2 * t), lambda s: (7 * s + 8) / (s * (s + 2)), (), ()),
    'c': (lambda t: 6 * np.sin(3 * t) + 8 * np.cos(3 * t), lambda s: (8 * s + 18) / (s**2 + 9), (), ()),
    'd': (lambda t: np.exp(-2 * t) * np.cosh(4 * t), lambda s: (s + 2) / ((s - 2) * (s + 6)), (), ()),
}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(s)': r'$\frac{4s + 2}{s^{2}}$',
        'b) F(s)': r'$\frac{7s + 8}{s(s + 2)}$',
        'c) F(s)': r'$\frac{8s + 18}{s^{2} + 9}$',
        'd) F(s)': r'$\frac{s + 2}{(s - 2)(s + 6)}$',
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

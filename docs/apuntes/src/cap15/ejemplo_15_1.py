"""Ejemplo 15.1 (Alexander y Sadiku, 3.ª ed., sección 15.2, p. 678): tres transformadas desde la definición.

a) u(t), b) e^(−at)u(t) y c) δ(t), con la integral (15.1) desde 0⁻. La del escalón es ∫ e^(−st) dt = 1/s
(para Re s > 0); la de la exponencial, la misma integral con s + a; la del impulso, la propiedad de selección:
e^(−s·0) = 1. Se comprueba en s = 3, con a = 2.

Respuesta del libro: a) 1/s, b) 1/(s + a), c) 1.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

A = 2.0  # valor de muestra de a para la comprobación
# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    'a': (lambda t: 1.0 + 0 * t, lambda s: 1 / s, (), ()),
    'b': (lambda t: np.exp(-A * t), lambda s: 1 / (s + A), (), ()),
    'c': (lambda t: 0.0 * t, lambda s: 1.0 + 0 * s, (), [(1.0, 0, 0.0)]),
}


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    return {
        'a) F(s)': r'1/s',
        'b) F(s)': r'1/(s + a)',
        'c) F(s)': r'1',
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

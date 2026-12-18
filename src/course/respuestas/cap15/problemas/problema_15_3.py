"""Problema 15.3 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): exponenciales por senoides e hiperbólicas.

a) e^(−2t)cos 3t, b) e^(−2t)sen 4t, c) e^(−3t)cosh 2t, d) e^(−4t)senh t y e) t·e^(−t)sen 2t. Desplazamiento en
frecuencia, e^(−at)f(t) ⇔ F(s + a); en c) y d), cosh y senh como suma de exponenciales; en e), además,
t·f(t) ⇔ −dF/ds. Las respuestas son fórmulas (texto); se comprueban en s = 3 contra la integral de la definición.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    'a': (lambda t: np.exp(-2 * t) * np.cos(3 * t), lambda s: (s + 2) / (s**2 + 4 * s + 13), (), ()),
    'b': (lambda t: np.exp(-2 * t) * np.sin(4 * t), lambda s: 4 / (s**2 + 4 * s + 20), (), ()),
    'c': (lambda t: np.exp(-3 * t) * np.cosh(2 * t), lambda s: (s + 3) / ((s + 1) * (s + 5)), (), ()),
    'd': (lambda t: np.exp(-4 * t) * np.sinh(t), lambda s: 1 / ((s + 3) * (s + 5)), (), ()),
    'e': (lambda t: t * np.exp(-t) * np.sin(2 * t), lambda s: (4 * s + 4) / (s**2 + 2 * s + 5) ** 2, (), ()),
}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(s)': r'$\frac{s + 2}{s^{2} + 4s + 13}$',
        'b) F(s)': r'$\frac{4}{s^{2} + 4s + 20}$',
        'c) F(s)': r'$\frac{s + 3}{(s + 1)(s + 5)}$',
        'd) F(s)': r'$\frac{1}{(s + 3)(s + 5)}$',
        'e) F(s)': r'$\frac{4s + 4}{(s^{2} + 2s + 5)^{2}}$',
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

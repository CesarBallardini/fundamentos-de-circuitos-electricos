"""Problema 15.13 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): t·cos t, e^(−t)t·sen t y sen βt/t.

a) y b): t·f(t) ⇔ −dF/ds (en b, además, desplazamiento en frecuencia). c) División por t: f(t)/t ⇔ ∫ F(u) du
de s a ∞, con sen βt ⇔ β/(u² + β²), que da arctan(β/s). Se comprueba en s = 3, con β = 2 en c).
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

BETA = 2.0  # valor de muestra de β para la comprobación
# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    'a': (lambda t: t * np.cos(t), lambda s: (s**2 - 1) / (s**2 + 1) ** 2, (), ()),
    'b': (lambda t: np.exp(-t) * t * np.sin(t), lambda s: (2 * s + 2) / (s**2 + 2 * s + 2) ** 2, (), ()),
    'c': (lambda t: np.sin(BETA * t) / t, lambda s: np.arctan(BETA / s), (), ()),
}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(s)': r'$\frac{s^{2} - 1}{(s^{2} + 1)^{2}}$',
        'b) F(s)': r'$\frac{2s + 2}{(s^{2} + 2s + 2)^{2}}$',
        'c) F(s)': r'$\arctan\frac{\beta}{s} = \frac{\pi}{2} - \arctan\frac{s}{\beta}$',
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

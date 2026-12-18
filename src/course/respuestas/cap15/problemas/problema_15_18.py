"""Problema 15.18 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): escalera y trapecio.

a) Escalera que vale 1, 2 y 3 en los tramos (0, 1), (1, 2) y (2, 3) s: u(t) + u(t − 1) + u(t − 2) − 3u(t − 3).
b) Trapecio de altura 2 entre 0 y 4 s (sube en (0, 1), baja en (3, 4)), suma de rampas:
2t·u(t) − 2(t − 1)u(t − 1) − 2(t − 3)u(t − 3) + 2(t − 4)u(t − 4). Se comprueba en s = 3.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    'a': (
        lambda t: np.floor(t + 1) * (t < 3),
        lambda s: (1 + np.exp(-s) + np.exp(-2 * s) - 3 * np.exp(-3 * s)) / s,
        [1, 2, 3],
        (),
    ),
    'b': (
        lambda t: np.clip(np.minimum(2 * t, 2 * (4 - t)), 0, 2),
        lambda s: 2 * (1 - np.exp(-s) - np.exp(-3 * s) + np.exp(-4 * s)) / s**2,
        [1, 3, 4],
        (),
    ),
}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(s)': r'$\frac{1 + e^{-s} + e^{-2s} - 3e^{-3s}}{s}$',
        'b) F(s)': r'$\frac{2(1 - e^{-s} - e^{-3s} + e^{-4s})}{s^{2}}$',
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

"""Problema 15.10 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): derivada de t·e^(−t)cos t, por dos caminos.

g(t) = d/dt[t·e^(−t)cos t]. Primer camino: L[t·e^(−t)cos t] = (s² + 2s)/(s² + 2s + 2)², que en t = 0 vale 0,
y la derivación da G = s·F(s) − f(0). Segundo camino: se deriva primero,
g = e^(−t)cos t − t·e^(−t)cos t − t·e^(−t)sen t, y se transforman los tres términos. Se comprueba en s = 3 con la
integral de la definición, la fórmula y el primer camino.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    '': (
        lambda t: np.exp(-t) * (np.cos(t) - t * np.cos(t) - t * np.sin(t)),
        lambda s: (s**3 + 2 * s**2) / (s**2 + 2 * s + 2) ** 2,
        (),
        (),
    ),
}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'G(s)': r'$\frac{s^{3} + 2s^{2}}{(s^{2} + 2s + 2)^{2}}$',
    }


def comprobar():
    """G(3) por la definición (la integral, calculada numéricamente) y por la fórmula de la respuesta."""
    f, F, cortes, impulsos = PARES['']
    return {
        'G(3) por la definición': laplace(f, 3.0, cortes, impulsos),
        'G(3) por la fórmula': F(3.0),
        'G(3) por s·F(s), porque f(0) es 0': 3.0 * laplace(lambda t: t * np.exp(-t) * np.cos(t), 3.0),
    }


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

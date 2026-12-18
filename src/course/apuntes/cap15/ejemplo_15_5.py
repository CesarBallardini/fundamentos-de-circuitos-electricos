"""Ejemplo 15.5 (Alexander y Sadiku, 3.ª ed., sección 15.3, p. 688): la función compuerta.

g(t) vale 10 entre t = 2 y t = 3 s (figura 15.5): g = 10[u(t − 2) − u(t − 3)], y por desplazamiento en el
tiempo G(s) = 10(e^(−2s) − e^(−3s))/s. Se comprueba en s = 3.

Respuesta del libro: G(s) = (10/s)(e^(−2s) − e^(−3s)).
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    '': (lambda t: 10.0 * ((t >= 2) & (t < 3)), lambda s: 10 * (np.exp(-2 * s) - np.exp(-3 * s)) / s, [2, 3], ()),
}


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    return {
        'G(s)': r'10(e^(−2s) − e^(−3s))/s',
    }


def comprobar():
    """G(3) por la definición (la integral, calculada numéricamente) y por la fórmula de la respuesta."""
    f, F, cortes, impulsos = PARES['']
    return {
        'G(3) por la definición': laplace(f, 3.0, cortes, impulsos),
        'G(3) por la fórmula': F(3.0),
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

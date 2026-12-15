"""Problema 15.5 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): siete transformadas con las propiedades.

a) t²cos(2t + 30°): cos(2t + 30°) ⇔ (s cos 30° − 2 sen 30°)/(s² + 4) y t²f ⇔ d²F/ds²; b) 3t⁴e^(−2t), con
tⁿ ⇔ n!/s^(n+1) desplazada; c) 2t − 4δ'(t), con δ'(t) ⇔ s; d) 2e^(−(t−1))u(t) = 2e·e^(−t) (no está retardada);
e) 5u(t/2) = 5u(t); f) 6e^(−t/3); g) δ^(n)(t) ⇔ s^n. Se comprueba en s = 3 (g, con n = 2); los impulsos entran por la
propiedad de selección.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad

N = 2  # orden de muestra de la derivada del impulso del inciso g)
# Cada inciso: f(t) (para t > 0), F(s) de la respuesta, los saltos de f y sus impulsos (A, n, T).
PARES = {
    'a': (
        lambda t: t**2 * np.cos(2 * t + np.pi / 6),
        lambda s: (np.sqrt(3) * s**3 - 6 * s**2 - 12 * np.sqrt(3) * s + 8) / (s**2 + 4) ** 3,
        (),
        (),
    ),
    'b': (lambda t: 3 * t**4 * np.exp(-2 * t), lambda s: 72 / (s + 2) ** 5, (), ()),
    'c': (lambda t: 2 * t, lambda s: 2 / s**2 - 4 * s, (), [(-4.0, 1, 0.0)]),
    'd': (lambda t: 2 * np.exp(-(t - 1)), lambda s: 2 * np.e / (s + 1), (), ()),
    'e': (lambda t: 5.0 * (t / 2 >= 0), lambda s: 5 / s, (), ()),
    'f': (lambda t: 6 * np.exp(-t / 3), lambda s: 18 / (3 * s + 1), (), ()),
    'g': (lambda t: 0.0 * t, lambda s: s**N, (), [(1.0, N, 0.0)]),
}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(s)': r'$\frac{1.732s^{3} - 6s^{2} - 20.78s + 8}{(s^{2} + 4)^{3}}$',
        'b) F(s)': r'$\frac{72}{(s + 2)^{5}}$',
        'c) F(s)': r'$\frac{2}{s^{2}} - 4s$',
        'd) F(s)': r'$\frac{5.437}{s + 1}$',
        'e) F(s)': r'$\frac{5}{s}$',
        'f) F(s)': r'$\frac{18}{3s + 1}$',
        'g) F(s)': r'$s^{n}$',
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

"""Problema 17.19 (Alexander y Sadiku, 3.ª ed., sección 17.3): triángulos de base 2 s con vértice en t = 1, T = 4 s.

Un triángulo de altura A = 1 (la figura no la rotula; la serie escala con A) entre t = 0 y t = 2, y cero hasta
t = 4. Con el origen en el vértice, g(u) = 1 − ∣u∣ es par y tiene an = 4(1 − cos(nπ/2))/(n²π²); como f(t) = g(t − 1),
an = cos(nπ/2)·(…) y bn = sen(nπ/2)·(…). a0 = área/T = 1/4.
"""

import sys

import numpy as np

T = 4  # período [s]
A0 = 0.25  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 4 * (1 - np.cos(n * np.pi / 2)) * np.cos(n * np.pi / 2) / (n * np.pi) ** 2


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 4 * (1 - np.cos(n * np.pi / 2)) * np.sin(n * np.pi / 2) / (n * np.pi) ** 2


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'f(t)': r'$\dfrac{A}{4} + \displaystyle\sum_{n=1}^{\infty}\dfrac{4A}{n^2\pi^2}\left(1 - \cos'
        r'\dfrac{n\pi}{2}\right)\cos\dfrac{n\pi(t - 1)}{2}$',
        'a1…a4': limpio(an(np.arange(1, 5))),
        'b1…b4': limpio(bn(np.arange(1, 5))),
    }


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

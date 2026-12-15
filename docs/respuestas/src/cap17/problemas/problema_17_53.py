"""Problema 17.53 (Alexander y Sadiku, 3.ª ed., sección 17.6): f = e^(−t) en 0 < t < 1, serie exponencial.

Con T = 1 y ω0 = 2π, cn = ∫e^(−(1 + j2nπ)t)dt de 0 a 1 = (1 − e^(−1)e^(−j2nπ))/(1 + j2nπ), y como
e^(−j2nπ) = 1, cn = (1 − e^(−1))/(1 + j2nπ).
"""

import sys

import numpy as np

T = 1  # período [s]
C0 = 1 - np.exp(-1)  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return (1 - np.exp(-1)) / (1 + 2j * np.pi * n)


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
        'cn': r'$\dfrac{1 - e^{-1}}{1 + j2n\pi}$',
        'c0': limpio(C0)[0],
        'c1…c3': limpio(cn(np.arange(1, 4))),
        'f(t)': r'$\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{0.6321}{1 + j2n\pi}e^{j2n\pi t}$',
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

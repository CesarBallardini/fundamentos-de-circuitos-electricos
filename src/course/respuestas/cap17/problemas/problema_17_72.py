"""Problema 17.72 (Alexander y Sadiku, 3.ª ed., sección 17.8): pulsos de −10 y 10 con tres segundos en cero, T = 5 s.

f vale −10 en −1 < t < 0, 10 en 0 < t < 1 y 0 en 1 < t < 4 (T = 5 s, ω0 = 2π/5). Es impar: a0 = an = 0 y
bn = (4/T)∫10 sen nω0t dt de 0 a 1 = 8(1 − cos nω0)/(nω0) = 20(1 − cos(2nπ/5))/(nπ).
"""

import sys

import numpy as np

T = 5  # período [s]
A0 = 0  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 0 * n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 20 * (1 - np.cos(2 * n * np.pi / 5)) / (n * np.pi)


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
        'f(t)': r'$\dfrac{20}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{1 - \cos(2n\pi/5)}{n}\,'
        r'\text{sen}\dfrac{2n\pi t}{5}$',
        'b1…b5': limpio(bn(np.arange(1, 6))),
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

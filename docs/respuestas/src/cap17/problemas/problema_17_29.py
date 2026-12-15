"""Problema 17.29 (Alexander y Sadiku, 3.ª ed., sección 17.3): diente de sierra −t y t − π, media onda, T = 2π.

f = −t en 0 < t < π y t − π en π < t < 2π: f(t + π) = −f(t), media onda, así que a0 = 0 y sólo hay n impares:
an = (2/π)∫(−t)cos nt dt de 0 a π = 2(1 − cos nπ)/(πn²) y bn = (2/π)∫(−t)sen nt dt = 2 cos nπ/n.
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
A0 = 0  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 4 / (np.pi * n**2) * np.mod(n, 2)


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return -2 / n * np.mod(n, 2)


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
        'f(t)': r'$\displaystyle\sum_{n\ \text{impar}}\left(\dfrac{4}{\pi n^2}\cos nt - \dfrac{2}{n}\,'
        r'\text{sen}\,nt\right)$',
        'a1…a5': limpio(an(np.arange(1, 6))),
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

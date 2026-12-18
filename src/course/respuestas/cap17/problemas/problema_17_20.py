"""Problema 17.20 (Alexander y Sadiku, 3.ª ed., sección 17.3): trapecio de altura 4, T = 6 s.

f sube de 0 a 4 en 1 < t < 2, vale 4 en 2 < t < 4, baja a 0 en 4 < t < 5 y vale 0 en −1 < t < 1 (T = 6 s,
ω0 = π/3). Es par respecto de t = 3 y, con el origen en t = 0, an = (4/T)[∫4(t − 1)cos ωt dt de 1 a 2 +
∫4 cos ωt dt de 2 a 3] = 24(cos(2nπ/3) − cos(nπ/3))/(n²π²), bn = 0; a0 = área/T = 12/6 = 2. Las tres primeras
armónicas no nulas son n = 1, 3 y 5; con ellas y la cd se estima f(2), que vale 4.
"""

import sys

import numpy as np

T = 6  # período [s]
A0 = 2  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 24 * (np.cos(2 * n * np.pi / 3) - np.cos(n * np.pi / 3)) / (n * np.pi) ** 2


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 0 * n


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
        'f(t)': r'$2 + \dfrac{24}{\pi^2}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(2n\pi/3) - \cos(n'
        r'\pi/3)}{n^2}\cos\dfrac{n\pi t}{3}$',
        'a1, a3, a5': limpio(an(np.array([1, 3, 5]))),
        'f(2) con cd y n = 1, 3, 5': A0
        + float(np.sum(an(np.array([1, 3, 5])) * np.cos(np.array([1, 3, 5]) * np.pi / 3 * 2))),
        'f(2) exacto': float(4),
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

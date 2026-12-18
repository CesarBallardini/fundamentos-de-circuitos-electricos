"""Problema 17.21 (Alexander y Sadiku, 3.ª ed., sección 17.3): triángulos de altura 2 y base 2 centrados en 0, T = 4 s.

f = 2(1 − ∣t∣) en −1 < t < 1 y 0 en el resto del período (T = 4 s, ω0 = π/2). Es par: a0 = área/T = 2/4,
bn = 0 y an = (4/T)∫2(1 − t)cos ωt dt de 0 a 1 = 2(1 − cos ω)/ω² con ω = nπ/2, es decir
an = 8(1 − cos(nπ/2))/(n²π²).
"""

import sys

import numpy as np

T = 4  # período [s]
A0 = 0.5  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 8 * (1 - np.cos(n * np.pi / 2)) / (n * np.pi) ** 2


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
        'f(t)': r'$\dfrac12 + \dfrac{8}{\pi^2}\displaystyle\sum_{n=1}^{\infty}\dfrac{1 - \cos(n'
        r'\pi/2)}{n^2}\cos\dfrac{n\pi t}{2}$',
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

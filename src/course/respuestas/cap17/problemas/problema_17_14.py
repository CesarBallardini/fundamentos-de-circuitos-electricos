"""Problema 17.14 (Alexander y Sadiku, 3.ª ed., sección 17.2): 2 + Σ 10/(n³ + 1) cos(2nt + nπ/4) en senos y cosenos.

Con cos(x + θ) = cos θ cos x − sen θ sen x, x = 2nt y θ = nπ/4: an = 10 cos(nπ/4)/(n³ + 1) y
bn = −10 sen(nπ/4)/(n³ + 1). El período es π (ω0 = 2).
"""

import sys

import numpy as np

T = np.pi  # período [s]
C0 = 2  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return 10 / (n**3 + 1) * np.exp(1j * n * np.pi / 4) / 2


def an(n):
    """Coeficiente de cos nω0t: an = 2 Re cn."""
    return 2 * np.real(cn(n))


def bn(n):
    """Coeficiente de sen nω0t: bn = −2 Im cn."""
    return -2 * np.imag(cn(n))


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
        'f(t)': r'$2 + \displaystyle\sum_{n=1}^{\infty}\dfrac{10}{n^3 + 1}\left(\cos\dfrac{n\pi}{4}\cos'
        r' 2nt - \text{sen}\dfrac{n\pi}{4}\,\text{sen}\,2nt\right)$',
        'an': r'$\dfrac{10\cos(n\pi/4)}{n^3 + 1}$',
        'bn': r'$-\dfrac{10\,\text{sen}(n\pi/4)}{n^3 + 1}$',
        'a1…a3': limpio(an(np.arange(1, 4))),
        'b1…b3': limpio(bn(np.arange(1, 4))),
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

"""Problema 17.25 (Alexander y Sadiku, 3.ª ed., sección 17.3): rampa, cero y rampa negada, T = 3 s.

f = t en 0 < t < 1, 0 en 1 < t < 2 y 2 − t en 2 < t < 3 (T = 3 s, ω0 = 2π/3). El tramo de 2 < t < 3 es el
primero negado y retardado 2 s, así que, con θ = 2nπ/3, cn = (1/3)(1 − e^(−j2θ))·∫t e^(−jθt) dt de 0 a 1, y
∫t e^(−jθt) dt = j e^(−jθ)/θ − (1 − e^(−jθ))/θ². a0 = 0 y las armónicas múltiplos de 3 se anulan.
"""

import sys

import numpy as np

T = 3  # período [s]
C0 = 0  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    th = 2 * n * np.pi / 3
    integral = 1j * np.exp(-1j * th) / th - (1 - np.exp(-1j * th)) / th**2  # ∫t e^(−jθt) dt de 0 a 1
    return (1 - np.exp(-2j * th)) * integral / 3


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
        'cn': r'$\dfrac{1 - e^{-j4n\pi/3}}{3}\left[\dfrac{je^{-j\theta}}{\theta} - \dfrac{1 - e^{-j'
        r'\theta}}{\theta^2}\right]$, $\theta = \dfrac{2n\pi}{3}$',
        'f(t)': r'$\displaystyle\sum_{n=1}^{\infty}\left(a_n\cos\dfrac{2n\pi t}{3} + b_n\,\text{sen}'
        r'\dfrac{2n\pi t}{3}\right)$, $a_n = 2\,\text{Re}\,c_n$, $b_n = -2\,\text{Im}\,c_n$',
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

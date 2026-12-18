"""Problema 17.11 (Alexander y Sadiku, 3.ª ed., sección 17.2): rampa de 0 a 1, meseta de 1 y cero, T = 4 s.

y = t + 1 en −1 < t < 0, 1 en 0 < t < 1 y 0 en 1 < t < 3 (T = 4 s, ω0 = π/2). Con a = nπ/2,
cn = (1/4)[∫(t + 1)e^(−jat) dt de −1 a 0 + ∫e^(−jat) dt de 0 a 1], por partes:
cn = (1/4)[j e^(−ja)/a + (1 − e^(ja))/a²]; c0 = área/T = 1.5/4 = 3/8.
"""

import sys

import numpy as np

T = 4  # período [s]
C0 = 3 / 8  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return (
        1j * np.exp(-1j * n * np.pi / 2) / (n * np.pi / 2) + (1 - np.exp(1j * n * np.pi / 2)) / (n * np.pi / 2) ** 2
    ) / 4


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
        'cn': r'$\dfrac14\left[\dfrac{j e^{-jn\pi/2}}{n\pi/2} + \dfrac{1 - e^{jn\pi/2}}{(n\pi/2)^2}'
        r'\right]$, $n \neq 0$; $c_0 = \dfrac38$',
        'c0': limpio(C0)[0],
        'c1…c3': limpio(cn(np.arange(1, 4))),
        'y(t)': r'$\displaystyle\sum_{n=-\infty}^{\infty} c_n e^{jn\pi t/2}$',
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

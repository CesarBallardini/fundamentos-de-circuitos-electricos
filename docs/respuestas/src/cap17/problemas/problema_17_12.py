"""Problema 17.12 (Alexander y Sadiku, 3.ª ed., sección 17.2): arcos de parábola t(2π − t), T = 2π.

v = t(2π − t) en 0 < t < 2π. a0 = (1/2π)∫(2πt − t²) dt = 2π²/3; con ∫t cos nt = 0, ∫t² cos nt = 4π/n²,
∫t sen nt = −2π/n y ∫t² sen nt = −4π²/n (de 0 a 2π): an = −4/n² y bn = 0 (la onda es par respecto de t = π).
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
A0 = 2 * np.pi**2 / 3  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return -4 / n**2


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
        'v(t) [V]': r'$\dfrac{2\pi^2}{3} - 4\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos nt}{n^2}$',
        'a0 [V]': A0,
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

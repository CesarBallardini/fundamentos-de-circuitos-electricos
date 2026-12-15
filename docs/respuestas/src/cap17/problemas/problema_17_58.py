"""Problema 17.58 (Alexander y Sadiku, 3.ª ed., sección 17.6): a0 = π/4, an y bn dados, en forma exponencial.

cn = (an − j·bn)/2 = ((−1)^n − 1)/(2πn²) − j(−1)^n/(2n). Al cambiar n por −n el término en j cambia de signo,
como pide c(−n) = conj(cn), así que la fórmula vale para todo n ≠ 0; c0 = π/4. Son los coeficientes de f = −t en
−π < t < 0 y 0 en 0 < t < π.
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
C0 = np.pi / 4  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return ((-1) ** n - 1) / (2 * np.pi * n**2) - 1j * (-1) ** n / (2 * n)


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
        'cn': r'$\dfrac{(-1)^n - 1}{2\pi n^2} - j\dfrac{(-1)^n}{2n}$, $n \neq 0$; $c_0 = \dfrac{\pi}{4}$',
        'f(t)': r'$\dfrac{\pi}{4} + \displaystyle\sum_{n \neq 0}\left[\dfrac{(-1)^n - 1}{2\pi n^2} - j'
        r'\dfrac{(-1)^n}{2n}\right]e^{jnt}$',
        'c0': limpio(C0)[0],
        'c1…c3': limpio(cn(np.arange(1, 4))),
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

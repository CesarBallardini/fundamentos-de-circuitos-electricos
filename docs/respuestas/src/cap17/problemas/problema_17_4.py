"""Problema 17.4 (Alexander y Sadiku, 3.ª ed., sección 17.2): diente de sierra de 10 a 0, T = 2 s.

f = 10 − 5t en 0 < t < 2 (ω0 = π): es 10 menos el diente de sierra de la tabla 17.3 con A = 10, así que
a0 = 5, an = 0 y bn = 10/(nπ). Las amplitudes son An = 10/(nπ) y las fases φn = −90° (senos puros).
"""

import sys

import numpy as np

T = 2  # período [s]
A0 = 5  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 0 * n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 10 / (n * np.pi)


def cn(n):
    """Coeficiente complejo cn = (an − j·bn)/2 (n ≥ 1)."""
    return (an(n) - 1j * bn(n)) / 2


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def fases(c, amplitudes):
    """Ángulo en grados de cada coeficiente complejo; 0 donde la amplitud es nula (la fase no está definida)."""
    angulos = limpio(np.degrees(np.angle(c)))
    return [f if a else 0.0 for a, f in zip(amplitudes, angulos, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    c = cn(np.arange(1, 5))
    amplitudes = limpio(2 * np.abs(c))
    return {
        'f(t)': r'$5 + \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{1}{n}\,\text{sen}\,n\pi t$',
        'An (n = 1…4)': amplitudes,
        'φn (n = 1…4) [°]': fases(c, amplitudes),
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

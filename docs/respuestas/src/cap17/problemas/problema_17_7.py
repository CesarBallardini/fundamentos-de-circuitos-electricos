"""Problema 17.7 (Alexander y Sadiku, 3.ª ed., sección 17.2): 2 durante dos segundos y −1 durante uno, T = 3 s.

f vale 2 en 0 < t < 2 y −1 en 2 < t < 3 (T = 3 s, ω0 = 2π/3). a0 = (2·2 − 1)/3 = 1; por tramos, con
sen 2nω0 = sen(4nπ/3) y sen 3nω0 = 0: an = 3 sen(4nπ/3)/(nπ) y bn = 3(1 − cos(4nπ/3))/(nπ). Las armónicas
múltiplos de 3 se anulan.
"""

import sys

import numpy as np

T = 3  # período [s]
A0 = 1  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 3 / (n * np.pi) * np.sin(4 * n * np.pi / 3)


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 3 / (n * np.pi) * (1 - np.cos(4 * n * np.pi / 3))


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
        'a0': A0,
        'an': r'$\dfrac{3}{n\pi}\,\text{sen}\dfrac{4n\pi}{3}$',
        'bn': r'$\dfrac{3}{n\pi}\left(1 - \cos\dfrac{4n\pi}{3}\right)$',
        'a1…a4': limpio(an(np.arange(1, 5))),
        'b1…b4': limpio(bn(np.arange(1, 5))),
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

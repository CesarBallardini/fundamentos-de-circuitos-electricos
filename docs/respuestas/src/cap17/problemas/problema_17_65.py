"""Problema 17.65 (Alexander y Sadiku, 3.ª ed., sección 17.6): espectros de una serie de n impares.

An∠φn = an − j·bn = 20/(n²π²) + j3/(nπ), en ω = 2n rad/s (n = 1, 3, 5, 7, 9; las pares no existen).
"""

import sys

import numpy as np

T = np.pi  # período [s]
C0 = 0  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return (20 / (n * np.pi) ** 2 + 3j / (n * np.pi)) / 2 * np.mod(n, 2)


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
    c = cn(np.array([1, 3, 5, 7, 9]))
    amplitudes = limpio(2 * np.abs(c))
    return {
        'An (n = 1, 3, 5, 7, 9)': amplitudes,
        'φn (n = 1, 3, 5, 7, 9) [°]': fases(c, amplitudes),
        'An': r'$\sqrt{\dfrac{400}{n^4\pi^4} + \dfrac{9}{n^2\pi^2}}$',
        'φn': r'$\tan^{-1}\dfrac{3n\pi}{20}$',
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

"""Problema 17.27 (Alexander y Sadiku, 3.ª ed., sección 17.3): rampa f = t en −1 < t < 1 y cero hasta t = 3, T = 4 s.

Es impar (sin media onda), con ω0 = π/2: bn = (4/T)∫t sen ωt dt de 0 a 1 = −2 cos(nπ/2)/(nπ) +
4 sen(nπ/2)/(n²π²). c) Parseval con las cinco primeras armónicas, todas no nulas: Frms = sqrt(Σ bn²/2); el valor
exacto es sqrt((1/4)∫t² dt de −1 a 1) = sqrt(1/6).
"""

import sys

import numpy as np

T = 4  # período [s]
A0 = 0  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 0 * n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return -2 * np.cos(n * np.pi / 2) / (n * np.pi) + 4 * np.sin(n * np.pi / 2) / (n * np.pi) ** 2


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
        'a) simetría': r'impar (sin media onda)',
        'b) a3': float(0),
        'b) b3': float(bn(3)),
        'bn': r'$-\dfrac{2}{n\pi}\cos\dfrac{n\pi}{2} + \dfrac{4}{n^2\pi^2}\,\text{sen}\dfrac{n\pi}{2}$',
        'c) Frms con n = 1…5': float(np.sqrt(np.sum(bn(np.arange(1, 6)) ** 2) / 2)),
        'c) Frms exacto': float(np.sqrt(1 / 6)),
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

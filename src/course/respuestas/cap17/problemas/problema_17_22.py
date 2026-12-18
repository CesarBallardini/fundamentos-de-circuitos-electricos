"""Problema 17.22 (Alexander y Sadiku, 3.ª ed., sección 17.3): rampas en V de 4∣t∣ para ∣t∣ < 1, T = 4 s.

f = 4∣t∣ en −1 < t < 1 y 0 en 1 < ∣t∣ < 2 (T = 4 s, ω0 = π/2). Es par: a0 = área/T = 4/4 = 1, bn = 0 y
an = (4/T)∫4t cos ωt dt de 0 a 1 = 4[sen ω/ω + (cos ω − 1)/ω²] con ω = nπ/2.
"""

import sys

import numpy as np

T = 4  # período [s]
A0 = 1  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 8 * np.sin(n * np.pi / 2) / (n * np.pi) + 16 * (np.cos(n * np.pi / 2) - 1) / (n * np.pi) ** 2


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
        'a0': A0,
        'an': r'$\dfrac{8}{n\pi}\,\text{sen}\dfrac{n\pi}{2} + \dfrac{16}{n^2\pi^2}\left(\cos\dfrac{n'
        r'\pi}{2} - 1\right)$',
        'bn': float(0),
        'a1…a4': limpio(an(np.arange(1, 5))),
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

"""Problema 17.9 (Alexander y Sadiku, 3.ª ed., sección 17.2): coseno de pico 10 rectificado en media onda, T = 8 s.

f = 10 cos(πt/4) en −2 < t < 2 y 0 en el resto del período (T = 8 s, ω0 = π/4). Es par, así que bn = 0;
a0 = (1/8)∫10 cos(πt/4) dt = 10/π, y con el producto de cosenos como suma, an = (4/8)∫10 cos(πt/4) cos(nπt/4) dt
de 0 a 2 da a1 = 5 y an = 20 cos(nπ/2)/(π(1 − n²)) para n ≥ 2. Las impares mayores que 1 se anulan.
"""

import sys

import numpy as np

T = 8  # período [s]
A0 = 10 / np.pi  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return (n == 1) * 5 + (n != 1) * 20 * np.cos(n * np.pi / 2) / (np.pi * (1 - n**2 + (n == 1)))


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
        'an': r'$a_1 = 5$; $a_n = \dfrac{20\cos(n\pi/2)}{\pi(1 - n^2)}$, $n \geq 2$',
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

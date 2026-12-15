"""Problema 17.26 (Alexander y Sadiku, 3.ª ed., sección 17.3): escalones 5, 10, 5 y dos segundos en cero, T = 5 s.

f vale 5 en 1 < t < 2, 10 en 2 < t < 3, 5 en 3 < t < 4 y 0 en −1 < t < 1 (T = 5 s, ω0 = 2π/5). Es par
respecto de t = 0 si se toma un período de −2.5 a 2.5 (bn = 0); a0 = (5 + 10 + 5)/5 = 4, y por tramos, con
sen(8nπ/5) = −sen(2nπ/5) y sen(6nπ/5) = −sen(4nπ/5): an = −10(sen(2nπ/5) + sen(4nπ/5))/(nπ).
"""

import sys

import numpy as np

T = 5  # período [s]
A0 = 4  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return -10 / (n * np.pi) * (np.sin(2 * n * np.pi / 5) + np.sin(4 * n * np.pi / 5))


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
        'f(t)': r'$4 - \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\text{sen}(2n\pi/5) + '
        r'\text{sen}(4n\pi/5)}{n}\cos\dfrac{2n\pi t}{5}$',
        'a1…a5': limpio(an(np.arange(1, 6))),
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

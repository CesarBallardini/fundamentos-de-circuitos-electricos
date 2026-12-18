"""Problema 17.13 (Alexander y Sadiku, 3.ª ed., sección 17.2): semiondas senoidales de 10 y 20 de pico, alternadas.

h = 10 sen t en 0 < t < π y 20 sen(t − π) en π < t < 2π (T = 2π). Es h = 15∣sen t∣ − 5 sen t, y 15∣sen t∣
es la rectificada de onda completa de la tabla 17.3 con A = 15: a0 = 30/π, an = −60/(π(n² − 1)) para n par,
b1 = −5 y los demás bn nulos.
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
A0 = 30 / np.pi  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 60 / (np.pi * (1 - n**2 + (n == 1))) * (1 - np.mod(n, 2))


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return -5 * (n == 1)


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
        'h(t)': r'$\dfrac{30}{\pi} - 5\,\text{sen}\,t - \dfrac{60}{\pi}\displaystyle\sum_{n\ \text{par}}'
        r'\dfrac{\cos nt}{n^2 - 1}$',
        'a0': A0,
        'a1…a4': limpio(an(np.arange(1, 5))),
        'b1…b4': limpio(bn(np.arange(1, 5))),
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

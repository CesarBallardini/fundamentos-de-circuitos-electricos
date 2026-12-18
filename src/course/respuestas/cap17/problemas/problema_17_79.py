"""Problema 17.79 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): programa: la cuadrada de ±10.

La cuadrada de ±10 de la tabla 17.3 con T = 2 s: se integran (17.8) y (17.9) con scipy.integrate.quad,
separando las integrales en el salto de t = 1. El resultado reproduce bn = 4A/(nπ) para n impar y ceros para el
resto.
"""

import math
import sys

import numpy as np
from scipy.integrate import quad

A, T = 10.0, 2.0
W0 = 2 * math.pi / T


def f(x):
    """La cuadrada: A en la primera mitad del período y −A en la segunda."""
    return A if (x % T) < T / 2 else -A


def coeficiente(n, trigonometrica):
    """(2/T)∫f(x)·trig(nω0x) dx en un período, separada en el salto de t = 1."""
    tramos = ((0, 1), (1, 2))
    return 2 / T * sum(quad(lambda x: f(x) * trigonometrica(n * W0 * x), p, q)[0] for p, q in tramos)


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    a0 = sum(quad(f, p, q)[0] for p, q in ((0, 1), (1, 2))) / T
    return {
        'a0': limpio(a0)[0],
        'a1…a10': limpio([coeficiente(n, math.cos) for n in range(1, 11)]),
        'b1…b10': limpio([coeficiente(n, math.sin) for n in range(1, 11)]),
        'fórmula': r'$b_n = \dfrac{40}{n\pi}$ para $n$ impar; $a_n = 0$',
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

"""Problema 17.80 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): programa: media onda senoidal.

La media onda senoidal de la figura 17.82 (sen t en 0 < t < π, 0 en π < t < 2π): el programa integra
cn = (1/2π)∫sen t·e^(−jnt) dt de 0 a π con quad, la parte real y la imaginaria por separado; c(−n) = conj(cn).
"""

import math
import sys

import numpy as np
from scipy.integrate import quad


def c(n):
    """Cn = (1/2π)∫sen t·e^(−jnt) dt de 0 a π, la parte real y la imaginaria por separado."""
    re = quad(lambda x: math.sin(x) * math.cos(n * x), 0, math.pi)[0] / (2 * math.pi)
    im = -quad(lambda x: math.sin(x) * math.sin(n * x), 0, math.pi)[0] / (2 * math.pi)
    return complex(re, im)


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
        'c0': c(0).real,
        'c1…c10': limpio([c(n) for n in range(1, 11)]),
        'fórmula': r'$c_n = \dfrac{1}{\pi(1 - n^2)}$ para $n$ par, $c_{\pm1} = \mp\dfrac{j}{4}$, 0 para los demás '
        r'impares',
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

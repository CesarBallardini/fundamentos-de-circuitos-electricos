"""Ejemplo 17.4 (Alexander y Sadiku, 3.ª ed., sección 17.3, p. 772): coseno rectificado de media onda, T = 4 s.

Figura 17.15: f = cos(πt/2) en −1 < t < 1 y 0 en 1 < ∣t∣ < 2 (T = 4 s, ω0 = π/2). Es par: bn = 0,
a0 = (2/T)∫f dt y an = (4/T)∫f cos nω0t dt, de 0 a 1; aquí se integran numéricamente.

Respuesta del libro: a0 = 1/π, a1 = 1/2, an = −2(−1)^(n/2)/[π(n² − 1)] para n par (a2 = 2/(3π) = 0.2122,
a4 = −0.0424) y 0 para n impar mayor que 1.
"""

import math
import sys

import numpy as np
from scipy.integrate import quad

T = 4.0
W0 = 2 * math.pi / T


def a(n):
    """An = (4/T)∫cos(πt/2)·cos(nω0t) dt de 0 a 1 (n ≥ 1)."""
    return 4 / T * quad(lambda t: math.cos(math.pi * t / 2) * math.cos(n * W0 * t), 0, 1)[0]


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
        'a0': 2 / T * quad(lambda t: math.cos(math.pi * t / 2), 0, 1)[0],
        'a1…a4': limpio([a(n) for n in range(1, 5)]),
        'bn': 0.0,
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

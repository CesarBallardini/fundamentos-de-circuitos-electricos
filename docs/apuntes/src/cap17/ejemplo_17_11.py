"""Ejemplo 17.11 (Alexander y Sadiku, 3.ª ed., sección 17.6, p. 785): serie exponencial del diente de sierra, T = 1 s.

Figura 17.9: f = t en 0 < t < 1, T = 1 s (ω0 = 2π). cn = ∫t e^(−j2πnt) dt de 0 a 1 = j/(2nπ) para n ≠ 0, por
partes; c0 = 1/2. El programa integra numéricamente la parte real y la imaginaria. La fase es +90° para n > 0 y
−90° para n < 0, porque c(−n) = conj(cn).

Respuesta del libro: c0 = 1/2, cn = j/(2nπ); θn = 90° (errata: para n < 0 es −90°).
"""

import math
import sys

import numpy as np
from scipy.integrate import quad


def c(n):
    """Cn = ∫t e^(−j2πnt) dt de 0 a 1, la parte real y la imaginaria por separado."""
    re = quad(lambda t: t * math.cos(2 * math.pi * n * t), 0, 1)[0]
    im = -quad(lambda t: t * math.sin(2 * math.pi * n * t), 0, 1)[0]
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
    c1 = c(1)
    return {
        'c0': c(0).real,
        'c1…c3': limpio([c(n) for n in range(1, 4)]),
        'θn (n > 0) [°]': limpio(np.degrees(np.angle(c1)))[0],
        'θn (n < 0) [°]': limpio(np.degrees(np.angle(c1.conjugate())))[0],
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

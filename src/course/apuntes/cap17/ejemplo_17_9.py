"""Ejemplo 17.9 (Alexander y Sadiku, 3.ª ed., sección 17.5, p. 781): valor rms de la tensión del ejemplo 17.7.

La fuente del ejemplo 17.7 tiene cd 1 y armónicas de amplitud ∣Vn∣ = 2/sqrt(1 + n²); por Parseval, con las
cuatro primeras, Vrms = sqrt(1 + (1/2)Σ ∣Vn∣²). La función es v = πe^t/senh π en −π < t < π; su valor exacto, de
integrar v² en un período, es sqrt(π coth π): la suma converge lentamente porque v salta en t = ±π.

Respuesta del libro: Vrms = sqrt(1 + (1/2)(2 + 0.8 + 0.4 + 0.2353)) = 1.649 V.
"""

import math
import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    n = np.arange(1, 5)
    amplitudes = 2 / np.sqrt(1 + n**2)
    cuadrado = quad(lambda t: (math.pi * math.exp(t) / math.sinh(math.pi)) ** 2, -math.pi, math.pi)[0]
    return {
        'Vrms con n ≤ 4 [V]': float(np.sqrt(1 + np.sum(amplitudes**2) / 2)),
        'Vrms exacto [V]': math.sqrt(cuadrado / (2 * math.pi)),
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

"""Ejemplo 17.10 (Alexander y Sadiku, 3.ª ed., sección 17.6, p. 784): serie exponencial de f = e^t en 0 < t < 2π.

T = 2π y ω0 = 1: cn = (1/2π)∫e^t e^(−jnt) dt de 0 a 2π = (e^(2π) − 1)/(2π(1 − jn)), porque e^(−j2πn) = 1.
∣cn∣ = 85.07/sqrt(1 + n²) y θn = tan⁻¹ n. El programa calcula también c2 por integración numérica.

Respuesta del libro: cn = (e^(2π) − 1)/(2π(1 − jn)) = 85.07/(1 − jn).
"""

import math
import sys

import numpy as np
from scipy.integrate import quad


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    n = np.arange(5)
    c = (np.exp(2 * np.pi) - 1) / (2 * np.pi * (1 - 1j * n))
    re = quad(lambda t: math.exp(t) * math.cos(2 * t), 0, 2 * math.pi)[0] / (2 * math.pi)
    im = -quad(lambda t: math.exp(t) * math.sin(2 * t), 0, 2 * math.pi)[0] / (2 * math.pi)
    return {
        '∣cn∣ (n = 0…4)': limpio(np.abs(c)),
        'θn (n = 0…4) [°]': limpio(np.degrees(np.angle(c))),
        'c2 por integración': complex(round(re, 9), round(im, 9)),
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

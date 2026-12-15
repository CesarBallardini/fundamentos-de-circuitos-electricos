"""Ejemplo 17.1 (Alexander y Sadiku, 3.ª ed., sección 17.2, pp. 760–762): la onda cuadrada de 0 a 1 y Gibbs.

Figura 17.1: f vale 1 en 0 < t < 1 y 0 en 1 < t < 2, con T = 2 s y ω0 = π. Los coeficientes se calculan con
las integrales (17.6)–(17.9), numéricamente: a0 = (1/T)∫f dt, an = (2/T)∫f cos nω0t dt, bn = (2/T)∫f sen nω0t dt,
sólo sobre 0 < t < 1, donde f no es nula. La suma truncada hasta n = 11 tiene su primer máximo, el sobrepaso de
Gibbs, donde se anula su derivada, Σ cos nπt (n impar) = sen 12πt/(2 sen πt): en t = 1/12 s.

Respuesta del libro: a0 = 1/2, an = 0, bn = 2/(nπ) para n impar y 0 para n par; fases de −90°.
"""

import math
import sys

import numpy as np
from scipy.integrate import quad

T = 2.0
W0 = 2 * math.pi / T


def coeficientes(n):
    """(an, bn) por integración numérica: f = 1 en 0 < t < 1 y 0 en el resto del período."""
    an = 2 / T * quad(lambda t: math.cos(n * W0 * t), 0, 1)[0]
    bn = 2 / T * quad(lambda t: math.sin(n * W0 * t), 0, 1)[0]
    return an, bn


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    a0 = quad(lambda t: 1.0, 0, 1)[0] / T
    an, bn = zip(*(coeficientes(n) for n in range(1, 6)), strict=True)
    n = np.arange(1, 12, 2)  # suma hasta la armónica 11 (sólo hay impares)
    pico = 0.5 + float(np.sum(2 / (n * np.pi) * np.sin(n * np.pi / 12)))  # en t = 1/12 s
    return {
        'a0': a0,
        'a1…a5': limpio(an),
        'b1…b5': limpio(bn),
        'φn (n impar) [°]': float(np.degrees(np.angle(an[0] - 1j * bn[0]))),
        'suma hasta n = 11 en t = 1/12 s': pico,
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

"""Ejemplo 17.5 (Alexander y Sadiku, 3.ª ed., sección 17.3, p. 773): triangular impar y de media onda, T = 4 s.

Figura 17.17: f = t en −1 < t < 1 y 2 − t en 1 < t < 3 (T = 4 s, ω0 = π/2). Es impar y de media onda, así que
sólo hay senos de orden impar: bn = (8/T)∫t sen nω0t dt de 0 a 1 = 8 sen(nπ/2)/(n²π²).

Respuesta del libro: bn = 8(−1)^((n−1)/2)/(n²π²) para n impar y 0 para n par.
"""

import sys

import numpy as np


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    n = np.arange(1, 6)
    bn = 8 * np.sin(n * np.pi / 2) / (n * np.pi) ** 2
    return {'a0': 0.0, 'b1…b5': limpio(bn)}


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

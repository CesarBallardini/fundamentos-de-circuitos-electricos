"""Ejemplo 17.3 (Alexander y Sadiku, 3.ª ed., sección 17.3, p. 771): onda impar de pulsos de ±1, T = 4 s.

Figura 17.13: f vale 1 en 0 < t < 1, 0 en 1 < t < 2, y es impar, con T = 4 s (ω0 = π/2). Por la simetría impar
a0 = an = 0 y bn = (4/T)∫f sen nω0t dt de 0 a T/2 = (2/(nπ))(1 − cos(nπ/2)). Tiene armónicas pares porque no
tiene simetría de media onda.

Respuesta del libro: bn = (2/(nπ))(1 − cos(nπ/2)): b1 = b2 = 2/π, b3 = 2/(3π), b4 = 0.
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
    n = np.arange(1, 5)
    bn = 2 / (n * np.pi) * (1 - np.cos(n * np.pi / 2))
    return {'a0': 0.0, 'b1…b4': limpio(bn)}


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

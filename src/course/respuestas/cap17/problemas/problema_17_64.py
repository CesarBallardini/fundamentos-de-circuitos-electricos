"""Problema 17.64 (Alexander y Sadiku, 3.ª ed., sección 17.6): espectros de (10/π)[1 + (1/2)cos 2πt + …].

v = (10/π)[1 + (1/2)cos 2πt + (2/3)cos 4πt − (2/15)cos 6πt + …]: se distribuye 10/π en cada término, y el
signo menos del término en 6πt se traslada a la fase, 180°. ω0 = 2π rad/s; se usa la serie tal como está impresa.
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
    k = np.array([1, 1 / 2, 2 / 3, -2 / 15])  # factores de cada término, de n = 0 a 3
    return {
        'ω [rad/s]': limpio(2 * np.pi * np.arange(4)),
        'An': limpio(10 / np.pi * np.abs(k)),
        'φn [°]': [180.0 if x < 0 else 0.0 for x in k],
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

"""Ejemplo 17.6 (Alexander y Sadiku, 3.ª ed., sección 17.4, pp. 775–776): la onda cuadrada en un circuito RL.

Figura 17.20: la onda cuadrada del ejemplo 17.1 (0 a 1 V, T = 2 s) alimenta 5 Ω en serie con 2 H; vo está
sobre la bobina. Divisor de tensión, armónica por armónica: Vo = Vs·j2nπ/(5 + j2nπ), con Vs = (2/(nπ))∠−90° para
n impar. En cd la bobina es un cortocircuito y vo no tiene cd. An es la amplitud y φn la fase (referencia coseno).

Respuesta del libro: vo = Σ 4/sqrt(25 + 4n²π²) cos(nπt − tan⁻¹(2nπ/5)), n impar.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L = 5.0, 2.0
    salida = {'vo cd [V]': 0.0}  # en cd la bobina es un cortocircuito
    for n in (1, 3, 5, 7):
        w = n * np.pi
        vs = 2 / (n * np.pi) * np.exp(-1j * np.pi / 2)
        vo = vs * 1j * w * L / (R + 1j * w * L)
        salida[f'A{n} [V]'] = float(abs(vo))
        salida[f'φ{n} [°]'] = float(np.degrees(np.angle(vo)))
    return salida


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

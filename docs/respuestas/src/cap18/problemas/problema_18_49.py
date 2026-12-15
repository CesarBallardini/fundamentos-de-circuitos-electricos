"""Problema 18.49 (Alexander y Sadiku, 3.ª ed., sección 18.4): inductores acoplados con una senoide.

Fuente cos t V; 2 H y 1 H acoplados (M = 1 H) en serie; 2 Ω a tierra entre ellos y 1 Ω (vo) al final.

El punto del inductor de 2 H está del lado de la fuente y el del de 1 H, del lado de la carga.

Planteo: Mallas a ω = 1: (2 + j2)I1 − (2 + j)I2 = 1 y −(2 + j)I1 + (3 + j)I2 = 0 (la corriente de malla 2 sale por
el punto del segundo inductor, así que el término mutuo resta); vo = I2·1 Ω. Nota: Régimen permanente senoidal: con
una entrada cos t para todo t, la transformada de Fourier da el mismo resultado que el fasor.

Vo es el fasor de pico; vo(t) se escribe con su módulo y su ángulo.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w = 1.0  # rad/s
    L1, L2, M, R_a, R_b = 2.0, 1.0, 1.0, 2.0, 1.0  # H, H, H, Ω (a tierra), Ω (carga)
    # fmt: off
    Z = np.array([[R_a + 1j * w * L1,     -(R_a + 1j * w * M)],
                  [-(R_a + 1j * w * M),   R_a + R_b + 1j * w * L2]])
    # fmt: on
    I1, I2 = np.linalg.solve(Z, np.array([1.0, 0.0]))
    vo = complex(I2 * R_b)
    texto = rf'${abs(vo):.4g}\cos(t - {-math.degrees(cmath.phase(vo)):.2f}^\circ)$'
    return {'Vo [V]': vo, 'vo(t) [V]': texto}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 4.24 (Alexander y Sadiku, 3.ª ed., sección 4.4): transformaciones con una fuente controlada por Vx.

Figura 4.92: 40 V (+ en a); 8 Ω de a a b (Vx); 10 Ω de b a c y, en paralelo, la fuente de 3 A de b a c; 10 Ω de
c a tierra (el vertical); la fuente dependiente 2Vx entra a c desde tierra. 40 V con 8 Ω pasa a 5 A ∥ 8 Ω, y 3 A ∥
10 Ω a 30 V (+ hacia c) en serie con 10 Ω, por la que circula (vb − vc + 30)/10 de b a c. LCK en b y en c, con
Vx = 40 − vb.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Incógnitas vb, vc. LCK en b: (vb − 40)/8 + (vb − vc + 30)/10 = 0
    # LCK en c: −(vb − vc + 30)/10 + vc/10 − 2(40 − vb) = 0
    # fmt: off
    A = np.array([[1 / 8 + 1 / 10, -1 / 10],
                  [-1 / 10 + 2.0,  1 / 10 + 1 / 10]])
    # fmt: on
    vb, vc = np.linalg.solve(A, np.array([40 / 8 - 30 / 10, 30 / 10 + 80.0]))
    return {'Vx [V]': 40.0 - float(vb), 'v 10 Ω vertical [V]': float(vc)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

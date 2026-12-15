"""Problema 4.30 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de corriente controlada por ix.

Figura 4.98: 12 V (+ en a); 24 Ω de a a b (ix); 30 Ω de b a tierra; 60 Ω de b a c; 10 Ω de c a tierra y la
fuente dependiente 0.7ix que entra a c. 0.7ix ∥ 10 Ω pasa a 7ix en serie con 10 Ω, y con el 60 Ω, 7ix en serie con
70 Ω. LCK en b: ix = vb/30 + (vb − 7ix)/70, con ix = (12 − vb)/24.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Incógnitas vb, ix
    # fmt: off
    A = np.array([[-(1 / 30 + 1 / 70), 1.0 + 7 / 70],   # LCK en b
                  [1 / 24,             1.0]])           # rama de la fuente
    # fmt: on
    vb, ix = np.linalg.solve(A, np.array([0.0, 12 / 24]))
    return {'ix [A]': float(ix)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

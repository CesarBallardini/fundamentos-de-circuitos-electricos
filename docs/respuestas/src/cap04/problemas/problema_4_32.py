"""Problema 4.32 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de corriente controlada por ix entre dos nodos.

Figura 4.100: 60 V (+ en a); 15 Ω de a a b (ix); 50 Ω de b a tierra; 10 Ω de b a c y, en paralelo, la fuente
dependiente 0.5ix de b a c; 40 Ω de c a tierra. 0.5ix ∥ 10 Ω pasa a 5ix en serie con 10 Ω (empuja hacia c); con el
40 Ω, una rama de b a tierra de 50 Ω y fuente 5ix. LCK en b: ix = vb/50 + (vb + 5ix)/50, con ix = (60 − vb)/15.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Incógnitas vb, ix
    # fmt: off
    A = np.array([[2 / 50, 5 / 50 - 1.0],   # LCK en b
                  [1 / 15, 1.0]])           # rama de la fuente
    # fmt: on
    vb, ix = np.linalg.solve(A, np.array([0.0, 60 / 15]))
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

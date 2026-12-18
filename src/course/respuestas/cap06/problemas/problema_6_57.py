"""Problema 6.57 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductancia equivalente con una fuente controlada.

Figura 6.79: 4 H de a a X (corriente i), 3 H de X a b y, también de X a b, una fuente 2 di/dt (+ en X) en serie
con 5 H. Con corrientes iniciales nulas se trabaja con derivadas: con di/dt = 1 A/s, la LCK da i3' + i5' = 1 y la
LTK de la malla X–b, 3i3' = 2 + 5i5'. Leq es la tensión entre a y b: 4·1 + 3i3'.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Incógnitas i3' e i5' (derivadas de las corrientes de 3 H y 5 H) con di/dt = 1 A/s.
    i3, _ = np.linalg.solve([[1.0, 1.0], [3.0, -5.0]], [1.0, 2.0])
    return {'Leq [H]': 4 + 3 * float(i3)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 2.83 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un divisor que alimenta dos dispositivos.

Figura 2.142: una batería de 24 V con un fusible de 2 Ω (60 mA) alimenta el dispositivo 2 (24 V, 480 mW), en
paralelo con R1 + R2, y el dispositivo 1 (9 V, 45 mW), en paralelo con R2. Los dispositivos toman 20 mA y 5 mA.
Falta un dato para fijar R1 y R2: se elige que R2 lleve 25 mA (cinco veces la corriente del dispositivo 1); la
corriente total, 50 mA, queda bajo los 60 mA del fusible. Después se verifica el diseño con la caída del fusible,
por nodos, tomando los dispositivos como resistores (1200 Ω y 1800 Ω).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i_R2 = 25e-3  # elección de diseño, A
    R2 = 9.0 / i_R2
    R1 = (24.0 - 9.0) / (i_R2 + 0.045 / 9.0)
    # Verificación por nodos (F: dispositivo 2; M: dispositivo 1), con la batería y el fusible en Norton.
    R_d2, R_d1 = 24.0**2 / 0.480, 9.0**2 / 0.045
    # fmt: off
    G = np.array([[1 / 2 + 1 / R_d2 + 1 / R1, -1 / R1],
                  [-1 / R1,                   1 / R1 + 1 / R2 + 1 / R_d1]])
    # fmt: on
    v_F, v_M = np.linalg.solve(G, np.array([24.0 / 2.0, 0.0]))
    return {
        'R1 [Ω]': R1,
        'R2 [Ω]': R2,
        'I fusible [mA]': (24.0 - v_F) / 2.0 * 1e3,
        'V dispositivo 1 [V]': v_M,
        'V dispositivo 2 [V]': v_F,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

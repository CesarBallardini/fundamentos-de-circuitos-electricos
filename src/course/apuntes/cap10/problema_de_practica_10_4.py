"""Problema de práctica 10.4 (Alexander y Sadiku, 3.ª ed., sección 10.3, p. 421): un superlazo en un puente.

Figura 10.11 (dada con impedancias): fuente de 50∠0° V (+ arriba) y 10 Ω, con Io hacia la derecha, hasta el
vértice superior T de un puente; −j4 Ω de T al vértice izquierdo L, j8 Ω de T al derecho R, 5 Ω de L al inferior B
y −j6 Ω de R a B; B es el borne − de la fuente; fuente de 2∠0° A de L a R por la diagonal.

Planteo: lazo 1 (fuente, 10 Ω, −j4 Ω y 5 Ω), lazo 2 (triángulo T-R-L) y lazo 3 (triángulo L-R-B), todos en sentido
horario; la fuente de corriente es común a los lazos 2 y 3 (superlazo): I3 − I2 = 2. Io = I1.

Respuesta del libro: Io = 5.075∠5.943° A.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    # fmt: off
    #              I1                 I2          I3
    Z = np.array([[15 - 4j,           4j,         -5],        # lazo 1: −50 + 10I1 − j4(I1 − I2) + 5(I1 − I3) = 0
                  [-5 + 4j,           8j - 4j,    5 - 6j],    # superlazo: j8I2 − j6I3 + 5(I3 − I1) − j4(I2 − I1) = 0
                  [0,                 -1,         1]])        # fuente de corriente: I3 − I2 = 2
    # fmt: on
    I1, I2, I3 = np.linalg.solve(Z, np.array([50, 0, 2]))
    return {'I2 [A]': complex(I2), 'I3 [A]': complex(I3), 'Io [A]': complex(I1)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema de práctica 13.6 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 573): el ejemplo 13.1 con la red T.

Figura 13.9: los dos puntos están arriba; I1 entra por el de j5 Ω, e I2, horaria, sale por el de j6 Ω, de modo que
la corriente que entra por el punto de la bobina 2 es −I2, y la red T se arma con M sin cambiar de signo:
jωLa = j5 − j3 = j2 Ω, jωLb = j6 − j3 = j3 Ω y jωLc = j3 Ω, con los bornes inferiores unidos (los dos lazos no
tienen otra conexión, así que unirlos en un punto no cambia ninguna corriente). Por Lc baja I1 − I2. Comprobación:
las ecuaciones de lazo del ejemplo 13.1, con las bobinas acopladas, dan las mismas corrientes.

Respuesta del libro: I1 = 13∠−49.4° A, I2 = 2.91∠14.04° A.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    XL1, XL2, XM = 5.0, 6.0, 3.0  # Ω
    Xa, Xb, Xc = XL1 - XM, XL2 - XM, XM
    # fmt: off
    T = np.array([[-4j + 1j * Xa + 1j * Xc, -1j * Xc],               # lazo 1: −j4 Ω, La y Lc
                  [-1j * Xc,                 12 + 1j * Xb + 1j * Xc]])  # lazo 2: Lc, Lb y 12 Ω
    acopladas = np.array([[-4j + 5j, -3j],
                          [-3j,      12 + 6j]])
    # fmt: on
    I1, I2 = (complex(x) for x in np.linalg.solve(T, np.array([12, 0])))
    J1, J2 = (complex(x) for x in np.linalg.solve(acopladas, np.array([12, 0])))
    return {
        'jωLa [Ω]': 1j * Xa,
        'jωLb [Ω]': 1j * Xb,
        'jωLc [Ω]': 1j * Xc,
        'I1 [A]': I1,
        'I2 [A]': I2,
        'I1 con las bobinas acopladas [A]': J1,
        'I2 con las bobinas acopladas [A]': J2,
    }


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

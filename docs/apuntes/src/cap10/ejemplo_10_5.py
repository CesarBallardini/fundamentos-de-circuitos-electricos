"""Ejemplo 10.5 (Alexander y Sadiku, 3.ª ed., sección 10.4, pp. 421–422): superposición con una frecuencia.

El circuito del ejemplo 10.3 (figura 10.7), resuelto por superposición (figura 10.12).

Con la fuente de corriente abierta, la de j20 V ve 4 − j2 Ω en serie con Z = (−j2) ∥ (8 + j10):
Io' = j20/(4 − j2 + Z). Con la fuente de tensión en corto, tres corrientes de lazo con I3 = 5 A dan Io'' = −I2.
La suma es la Io del ejemplo 10.3.

Respuesta del libro: Io' = −2.353 + j2.353 A, Io'' = −2.647 + j1.176 A, Io = −5 + j3.529 A.
"""

import sys

import numpy as np


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Z = par(-2j, 8 + 10j)  # 0.25 − j2.25 Ω
    Io_v = 20j / (4 - 2j + Z)  # sólo la fuente de j20 V
    # Sólo la fuente de 5 A (la de tensión en corto): tres corrientes de lazo, con I3 = 5.
    # fmt: off
    #              I1        I2       I3
    Z_lazos = np.array([[8 + 8j,   2j,     -10j],   # lazo 1
                        [2j,       4 - 4j,  2j],    # lazo 2
                        [0,        0,       1]])    # lazo 3: I3 = 5
    # fmt: on
    I1, I2, I3 = np.linalg.solve(Z_lazos, np.array([0, 0, 5]))
    Io_i = -I2
    return {
        'Io con la fuente de tensión [A]': Io_v,
        'Io con la fuente de corriente [A]': Io_i,
        'Io [A]': Io_v + Io_i,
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

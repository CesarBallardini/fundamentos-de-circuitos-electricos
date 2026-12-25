"""Problema de práctica 13.1 (Alexander y Sadiku, 3.ª ed., sección 13.2, p. 562): tensión con dos lazos acoplados.

Figura 13.10: fuente de 6∠90° V, 4 Ω y la bobina de j8 Ω (punto arriba) en el lazo 1; la bobina de j5 Ω (punto
abajo) y 10 Ω, con Vo (+ arriba), en el lazo 2; jωM = j1 Ω; corrientes de lazo horarias. I1 entra por el punto de
j8 e I2, que sube por j5, entra por el suyo: el término mutuo lleva signo más. Ecuaciones: (4 + j8)I1 + jI2 = j6 y
jI1 + (10 + j5)I2 = 0; Vo = 10 I2. Comprobación: potencia de la fuente igual a la de los dos resistores.

Respuesta del libro: Vo = 0.6∠−90° V.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    # fmt: off
    Z = np.array([[4 + 8j, 1j],          # lazo 1: 4 Ω, j8 Ω y la mutua
                  [1j,     10 + 5j]])    # lazo 2: j5 Ω, 10 Ω y la mutua
    # fmt: on
    Vs = 6j  # 6∠90° V
    I1, I2 = (complex(x) for x in np.linalg.solve(Z, np.array([Vs, 0])))
    return {
        'I1 [A]': I1,
        'I2 [A]': I2,
        'Vo [V]': 10 * I2,
        'P fuente [W]': (Vs * I1.conjugate()).real,
        'P resistores [W]': 4 * abs(I1) ** 2 + 10 * abs(I2) ** 2,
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

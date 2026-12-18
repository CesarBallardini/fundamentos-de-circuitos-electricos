"""Ejemplo 13.1 (Alexander y Sadiku, 3.ª ed., sección 13.2, p. 561): corrientes de lazo con dos bobinas acopladas.

Figura 13.9: fuente de 12∠0° V, −j4 Ω y la bobina de j5 Ω (punto arriba) en el lazo 1; la bobina de j6 Ω
(punto arriba) y 12 Ω en el lazo 2; jωM = j3 Ω; corrientes de lazo horarias. I1 entra por el punto de j5 e I2 sale
por el de j6: el término mutuo lleva signo menos. Ecuaciones: jI1 − j3I2 = 12 y −j3I1 + (12 + j6)I2 = 0.

Respuesta del libro: I1 = 13.01∠−49.39° A, I2 = 2.91∠14.04° A.
"""

import sys

import numpy as np


def texto(valor):
    """Cómo se imprime un valor: un complejo como a+bj, sin residuos de redondeo; una lista, separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(x) for x in valor)
    if isinstance(valor, complex):
        tope = 1e-9 * abs(valor)
        valor = complex(*(0.0 if abs(x) <= tope else x for x in (valor.real, valor.imag)))
    return f'{valor:.6g}'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    # fmt: off
    Z = np.array([[-4j + 5j, -3j],         # lazo 1: −j4 Ω, j5 Ω y la mutua
                  [-3j,      12 + 6j]])    # lazo 2: j6 Ω, 12 Ω y la mutua
    # fmt: on
    I1, I2 = np.linalg.solve(Z, np.array([12, 0]))
    return {'I1 [A]': I1, 'I2 [A]': I2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

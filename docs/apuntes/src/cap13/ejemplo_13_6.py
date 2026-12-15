"""Ejemplo 13.6 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 572): el problema de práctica 13.1 con el circuito T.

Figura 13.27: fuente de j6 V (la figura dice 60∠90°: errata), 4 Ω, j8 Ω (punto arriba), j5 Ω (punto abajo) y
10 Ω con Vo (+ arriba); jωM = j1 Ω. Con los puntos en lados opuestos se usa −M: el T tiene j9, j6 y −j1 Ω.
I1 es horaria e I2 antihoraria, y las dos bajan por la rama de −j1 Ω: (4 + j8)I1 − jI2 = j6 y
−jI1 + (10 + j5)I2 = 0; Vo = −10I2.

Respuesta del libro: con 100 − j ≈ 100, I2 = j0.06 A, I1 = 0.6 + j0.3 A y Vo = 0.6∠−90° V.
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
    La, Lb, Lc = 8j + 1j, 5j + 1j, -1j  # T con −M: los puntos están en lados opuestos
    # fmt: off
    Z = np.array([[4 + La + Lc, Lc],         # I1 (horaria) e I2 (antihoraria) bajan por Lc
                  [Lc,          10 + Lb + Lc]])
    # fmt: on
    I1, I2 = np.linalg.solve(Z, np.array([6j, 0]))
    return {'I1 [A]': I1, 'I2 [A]': I2, 'Vo [V]': -10 * I2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema de práctica 2.17 (Alexander y Sadiku, 3.ª ed., sección 2.8, p. 64): un amperímetro de tres rangos.

Con el arreglo de la figura 2.61 y un mecanismo de Im = 1 mA y Rm = 50 Ω, se diseñan los resistores en derivación de
los rangos a) 0-1 A, b) 0-100 mA y c) 0-10 mA con la ecuación (2.61) corregida: Rn = Im·Rm/(Ifs − Im).

Respuesta del libro: 0.05 Ω, 0.505 Ω y 5.556 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i_m, r_m = 1e-3, 50.0  # A, Ω: el mecanismo
    rangos = {'a) Rn 1 A [Ω]': 1.0, 'b) Rn 100 mA [Ω]': 0.1, 'c) Rn 10 mA [Ω]': 0.01}
    return {clave: i_m * r_m / (i_fs - i_m) for clave, i_fs in rangos.items()}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

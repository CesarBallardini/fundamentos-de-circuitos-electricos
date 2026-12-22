"""Problema de práctica 2.14 (Alexander y Sadiku, 3.ª ed., sección 2.7, p. 56): de estrella a delta.

Figura 2.51: estrella con R1 = 10 Ω hacia a, R2 = 20 Ω hacia b y R3 = 40 Ω hacia c. Cada resistor de la delta es la
suma de los productos de a dos de la estrella dividida por el resistor de la estrella opuesto (ecuaciones 2.53 a 2.55):
Ra une b y c, Rb une c y a, Rc une a y b.

Respuesta del libro: Ra = 140 Ω, Rb = 70 Ω, Rc = 35 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    r1, r2, r3 = 10.0, 20.0, 40.0  # Ω, hacia a, b y c
    suma = r1 * r2 + r2 * r3 + r3 * r1
    return {'Ra [Ω]': suma / r1, 'Rb [Ω]': suma / r2, 'Rc [Ω]': suma / r3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

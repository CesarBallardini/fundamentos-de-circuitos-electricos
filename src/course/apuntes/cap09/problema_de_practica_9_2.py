"""Problema de práctica 9.2 (Alexander y Sadiku, 3.ª ed., sección 9.2, p. 376): el desfase entre dos corrientes.

i1 = −4 sen(377t + 25°) e i2 = 5 cos(377t − 40°). En coseno con amplitud positiva,
−sen x = cos(x + 90°) da i1 = 4 cos(377t + 115°); el ángulo de I1/I2 es lo que i1 adelanta a i2.

Respuesta del libro: 155°, i1 adelanta a i2.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    I1 = -fasor(4, 25 - 90)  # −4 sen(377t + 25°) = −4 cos(377t − 65°)
    I2 = fasor(5, -40)
    return {'I1': I1, 'I2': I2, 'adelanto de i1 sobre i2 [°]': math.degrees(cmath.phase(I1 / I2))}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

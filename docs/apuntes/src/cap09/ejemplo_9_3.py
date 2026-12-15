"""Ejemplo 9.3 (Alexander y Sadiku, 3.ª ed., sección 9.3, pp. 381–382): operaciones con números complejos.

a) La raíz cuadrada de 40∠50° + 20∠−30°: la suma en forma rectangular y la raíz con la raíz del módulo y la
mitad del ángulo (la raíz principal). b) (10∠−30° + 3 − j4)/[(2 + j4)(3 − j5)*].

Respuesta del libro: a) 6.91∠12.81°; b) 0.565∠−160.13°.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    a = cmath.sqrt(fasor(40, 50) + fasor(20, -30))
    b = (fasor(10, -30) + (3 - 4j)) / ((2 + 4j) * (3 - 5j).conjugate())
    return {'a) z': a, 'b) z': b}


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

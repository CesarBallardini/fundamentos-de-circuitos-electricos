"""Ejemplo 9.6 (Alexander y Sadiku, 3.ª ed., sección 9.3, pp. 383–384): suma de dos senoides con fasores.

i1 = 4 cos(ωt + 30°) A e i2 = 5 sen(ωt − 20°) A = 5 cos(ωt − 110°) A. La suma de los fasores,
4∠30° + 5∠−110°, se hace en forma rectangular y se vuelve al tiempo con el módulo y el ángulo.

Respuesta del libro: i = 3.218 cos(ωt − 56.97°) A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    I_suma = fasor(4, 30) + fasor(5, -20 - 90)  # sen x = cos(x − 90°)
    return {'I [A]': I_suma, 'Im [A]': abs(I_suma), 'φ [°]': math.degrees(cmath.phase(I_suma))}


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

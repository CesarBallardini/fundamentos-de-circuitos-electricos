"""Ejemplo 9.2 (Alexander y Sadiku, 3.ª ed., sección 9.2, pp. 375–376): cuál de dos senoides se adelanta.

v1 = −10 cos(ωt + 50°) y v2 = 12 sen(ωt − 10°). En coseno con amplitud positiva, v1 = 10 cos(ωt − 130°)
(un signo menos suma o resta 180°) y v2 = 12 cos(ωt − 100°) (sen x = cos(x − 90°)). El ángulo del cociente de los
fasores, V2/V1, es lo que v2 adelanta a v1.

Respuesta del libro: v2 adelanta a v1 en 30°.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    V1 = -fasor(10, 50)  # −10 cos(ωt + 50°)
    V2 = fasor(12, -10 - 90)  # 12 sen(ωt − 10°) = 12 cos(ωt − 100°)
    return {'V1 [V]': V1, 'V2 [V]': V2, 'adelanto de v2 sobre v1 [°]': math.degrees(cmath.phase(V2 / V1))}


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

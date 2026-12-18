"""Ejemplo 9.13 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 397): un desfasador RC de 90°.

Figura 9.33: dos etapas iguales, un capacitor de −j20 Ω en serie y un resistor de 20 Ω en derivación,
con la salida en el segundo resistor. Desde el nodo V1, la segunda etapa es 20 − j20 Ω, en paralelo con 20 Ω; dos
divisores de tensión en cadena dan Vo/Vi.

Respuesta del libro: Vo = (1/3)∠90° Vi, un adelanto de 90°.
"""

import cmath
import math
import sys


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    R, Zc = 20.0, -20j
    Z = par(R, R + Zc)  # lo que ve V1 hacia la derecha
    V1_Vi = Z / (Z + Zc)
    Vo_Vi = V1_Vi * R / (R + Zc)
    return {'Vo/Vi': Vo_Vi, 'adelanto [°]': math.degrees(cmath.phase(Vo_Vi))}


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

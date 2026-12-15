"""Ejemplo 9.14 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 398): un desfasador RL de dos etapas.

Figura 9.35: 150 Ω en serie y 10 mH en derivación, luego 100 Ω en serie y 5 mH en derivación, con la
salida en el último inductor; a 2 kHz son j125.7 Ω y j62.83 Ω. Desde V1 se ve j125.7 Ω en paralelo con la segunda
etapa; dos divisores de tensión en cadena dan Vo/Vi.

Respuesta del libro: Vo = 0.1906∠100° Vi, un adelanto de 100°.
"""

import cmath
import math
import sys


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    omega = 2 * math.pi * 2e3
    ZL1, ZL2 = 1j * omega * 10e-3, 1j * omega * 5e-3
    Z = par(ZL1, 100 + ZL2)  # lo que ve V1 hacia la derecha
    Vo_Vi = Z / (Z + 150) * ZL2 / (100 + ZL2)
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

"""Ejemplo 13.4 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 570): impedancia reflejada de un transformador lineal.

Figura 13.24: fuente de 50∠60° V, Z1 = 60 − j100 Ω, primario de j20 Ω y secundario de j40 Ω (puntos
arriba), ωM = 5 Ω, Z2 = 30 + j40 Ω y ZL = 80 + j60 Ω. ZR = (ωM)²/(j40 + Z2 + ZL),
Zent = Z1 + j20 + ZR e I1 = 50∠60°/Zent.

Respuesta del libro: ZR = 0.14∠−51.84° Ω, Zent = 100.14∠−53.1° Ω, I1 = 0.5∠113.1° A.
"""

import cmath
import math
import sys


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
    Z1, XL1, XL2, XM, Z2, ZL = 60 - 100j, 20j, 40j, 5.0, 30 + 40j, 80 + 60j
    ZR = XM**2 / (XL2 + Z2 + ZL)  # impedancia reflejada
    Zent = Z1 + XL1 + ZR
    return {'ZR [Ω]': ZR, 'Zent [Ω]': Zent, 'I1 [A]': cmath.rect(50, math.radians(60)) / Zent}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 13.38 (Alexander y Sadiku, 3.ª ed., sección 13.5): impedancia de entrada con una carga nominal.

Transformador de 4 kVA y 2300/230 V (eficaces) con Zeq = 2∠10° Ω en el primario y una carga de factor de
potencia 0.6 en adelanto. El enunciado no da el tamaño de la carga: se supone que toma los 4 kVA nominales a 230 V,
ZL = V2²/S∠−53.13°. Zent = 2∠10° + ZL/n² con n = 0.1.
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
    n = 230 / 2300
    ZL = cmath.rect(230**2 / 4000, -math.acos(0.6))  # fp 0.6 en adelanto: ángulo negativo
    return {'ZL [Ω]': ZL, 'Zent [Ω]': cmath.rect(2, math.radians(10)) + ZL / n**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

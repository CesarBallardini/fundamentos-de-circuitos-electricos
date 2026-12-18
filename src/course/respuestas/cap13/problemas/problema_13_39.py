"""Problema 13.39 (Alexander y Sadiku, 3.ª ed., sección 13.5): corrientes con impedancias en los dos lados.

Transformador de 1200/240 V (eficaces) con 60∠−30° Ω en el lado de alta y una carga de 0.8∠10° Ω en el de
baja; se aplican 1200 V. La carga reflejada al primario es 0.8∠10°/n² = 20∠10° Ω; I1 = 1200/(60∠−30° + 20∠10°) e
I2 = I1/n, con I2 saliendo por el punto del secundario.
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
    n = 240 / 1200
    I1 = 1200 / (cmath.rect(60, math.radians(-30)) + cmath.rect(0.8, math.radians(10)) / n**2)
    return {'I1 [A]': I1, 'I2 [A]': I1 / n}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

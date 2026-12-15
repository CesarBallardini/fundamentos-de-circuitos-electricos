"""Ejemplo 13.11 (Alexander y Sadiku, 3.ª ed., sección 13.6, p. 583): corrientes de un autotransformador elevador.

Figura 13.44 (con los rótulos de vueltas corregidos): 120∠30° V entre la toma y la línea común, N1 = 80
vueltas abajo y N2 = 120 arriba; carga de 8 + j6 Ω sobre todo el devanado. V2 = (N1 + N2)/N1·V1, I2 = V2/ZL,
I1 = (N1 + N2)/N1·I2, Io = I2 − I1 (LCK en la toma) y S = |I2|²ZL.

Respuesta del libro: I1 = 75∠−6.87° A, I2 = 30∠−6.87° A, Io = 45∠173.13° A, S = 9∠36.87° kVA.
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
    N1, N2, ZL = 80, 120, 8 + 6j
    a = (N1 + N2) / N1
    V2 = a * cmath.rect(120, math.radians(30))
    I2 = V2 / ZL
    I1 = a * I2
    return {'I1 [A]': I1, 'I2 [A]': I2, 'Io [A]': I2 - I1, 'S carga [kVA]': abs(I2) ** 2 * ZL / 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

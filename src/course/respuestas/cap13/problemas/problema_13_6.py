"""Problema 13.6 (Alexander y Sadiku, 3.ª ed., sección 13.2): tensión y corriente de bobinas acopladas.

L1 = 40 mH con el punto arriba, L2 = 5 mH con el punto abajo y k = 0.6, a ω = 2000 rad/s (fasores de pico):
v1 = 10 cos 2000t sobre L1 e i2 = 2 sen 2000t = 2∠−90° A entrando por el borne de arriba de L2, que no tiene punto.
Como las corrientes entran por terminales opuestos, las mutuas llevan signo menos: V1 = jωL1·I1 − jωM·I2 y
V2 = jωL2·I2 − jωM·I1.
"""

import cmath
import math
import sys


def numero(x):
    """Número con 4 cifras significativas, como lo escribe la página de respuestas."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def senoide(x, omega):
    """Texto KaTeX de la función del tiempo del fasor x: A cos(ωt + φ), con A y φ (en grados) de x."""
    fase = math.degrees(cmath.phase(x))
    fase = round(180.0 if fase <= -180.0 + 1e-9 else fase, 10)
    argumento = f'{numero(omega)}t'
    if abs(fase) > 1e-9:
        argumento += f' {"-" if fase < 0 else "+"} {numero(abs(fase))}^\\circ'
    return f'${numero(abs(x))}\\cos({argumento})$'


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
    omega, L1, L2 = 2000.0, 40e-3, 5e-3
    M = 0.6 * math.sqrt(L1 * L2)
    V1, I2 = 10.0, cmath.rect(2, math.radians(-90))
    I1 = (V1 + 1j * omega * M * I2) / (1j * omega * L1)
    V2 = 1j * omega * L2 * I2 - 1j * omega * M * I1
    return {'I1 [A]': I1, 'i1(t) [A]': senoide(I1, omega), 'V2 [V]': V2, 'v2(t) [V]': senoide(V2, omega)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

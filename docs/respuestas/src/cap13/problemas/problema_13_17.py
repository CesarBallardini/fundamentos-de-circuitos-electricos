"""Problema 13.17 (Alexander y Sadiku, 3.ª ed., sección 13.2): impedancia de entrada a la frecuencia de una carga.

10 Ω y una bobina de 12 mH a tierra con el punto arriba, acoplada (k = 0.6) con una de 30 mH con el punto
abajo, que alimenta 60 Ω y una carga ZL = j40 Ω de 15 mH, de donde ω = 40/0.015 rad/s. Zent = 10 + jωL1 +
ω²M²/(60 + jωL2 + j40); la reflejada no depende de los puntos.
"""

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
    omega = 40 / 15e-3  # ZL = j40 Ω es una bobina de 15 mH
    L1, L2 = 12e-3, 30e-3
    M = 0.6 * math.sqrt(L1 * L2)
    Zent = 10 + 1j * omega * L1 + (omega * M) ** 2 / (60 + 1j * omega * L2 + 40j)
    return {'ω [rad/s]': omega, 'Zent [Ω]': Zent}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

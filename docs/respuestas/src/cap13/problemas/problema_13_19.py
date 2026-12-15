"""Problema 13.19 (Alexander y Sadiku, 3.ª ed., sección 13.2): red T equivalente de un transformador lineal.

Bobinas de j40 Ω (punto abajo; I1 entra por el borne de arriba) y j30 Ω (punto arriba; I2 entra por el
borne de arriba), con mutua j25 Ω y los bornes de abajo comunes. Como I1 entra por el borne sin punto y I2 por el
punto, V1 = j40I1 − j25I2 y V2 = −j25I1 + j30I2: la T usa jωM = −j25 Ω, con Za = j(ωL1 − ωM), Zb = j(ωL2 − ωM) y
Zc = jωM.
"""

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
    X1, X2, Xm = 40j, 30j, -25j  # Ω; la mutua lleva signo menos por los puntos
    return {'Za [Ω]': X1 - Xm, 'Zb [Ω]': X2 - Xm, 'Zc [Ω]': Xm}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

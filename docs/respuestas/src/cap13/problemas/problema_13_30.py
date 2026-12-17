"""Problema 13.30 (Alexander y Sadiku, 3.ª ed., sección 13.4): impedancia de entrada, por reflexión y por la T.

j40 Ω, 25 Ω y una bobina de j30 Ω a tierra (punto arriba), acoplada (j10 Ω) con una de j20 Ω (punto arriba)
cargada con 8 Ω y −j6 Ω. a) Zent = j40 + 25 + j30 + ω²M²/(j20 + 8 − j6). b) Con la T equivalente (puntos del
mismo lado: +M en la rama común): j20 Ω y j10 Ω en serie y j10 Ω común, Zent = j40 + 25 + j20 + j10 ∥ (j10 + 8 −
j6). Los dos métodos dan el mismo resultado.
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
    reflejada = 10**2 / (20j + 8 - 6j)
    Za = 40j + 25 + 30j + reflejada
    rama_comun, rama_secundario = 10j, 20j - 10j + 8 - 6j
    Zb = 40j + 25 + (30j - 10j) + 1 / (1 / rama_comun + 1 / rama_secundario)
    return {'Zent a) [Ω]': Za, 'Zent b) [Ω]': Zb}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 13.51 (Alexander y Sadiku, 3.ª ed., sección 13.5): corriente de la fuente con dos transformadores.

24∠0° V, 5 Ω, −j2 Ω, un ideal 1:2, 8 Ω, un ideal 1:3, 36 Ω y j18 Ω. Reflejando de atrás hacia adelante:
(36 + j18)/9 = 4 + j2; + 8; ÷ 4 → 3 + j0.5; Zent = 5 − j2 + 3 + j0.5 = 8 − j1.5 e I1 = 24/Zent. Los puntos no
cambian las impedancias reflejadas.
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
    Zent = 5 - 2j + (8 + (36 + 18j) / 3**2) / 2**2
    return {'Zent [Ω]': Zent, 'I1 [A]': 24 / Zent}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

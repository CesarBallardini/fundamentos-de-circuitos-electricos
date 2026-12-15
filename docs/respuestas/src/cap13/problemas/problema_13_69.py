"""Problema 13.69 (Alexander y Sadiku, 3.ª ed., sección 13.6): carga de un autotransformador para la máxima potencia.

Fuente de 120∠0° V (eficaz) con 75 + j125 Ω hasta la toma; N2 = 600 vueltas de la toma a la línea común y
N1 = 600 por encima; la carga ZL va sobre todo el devanado. Es un elevador con V2 = (1 + N1/N2)V1 = 2V1, y la carga
se ve como ZL/4 desde la fuente: máxima potencia con ZL/4 = (75 + j125)∗; Pmáx = 120²/(4·75).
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
    a = 1 + 600 / 600  # V2/V1
    Zth = 75 + 125j
    return {'ZL [Ω]': a**2 * Zth.conjugate(), 'Pmáx [W]': 120**2 / (4 * Zth.real)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

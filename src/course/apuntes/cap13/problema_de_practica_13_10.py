"""Problema de práctica 13.10 (Alexander y Sadiku, 3.ª ed., sección 13.6, p. 583): 60 VA como autotransformador.

Los devanados de un transformador de 60 VA y 120 V/10 V se conectan como en la figura 13.43b: el de 10 V en serie
sobre el de 120 V, con la fuente en la toma (120 V) y la carga en el extremo libre (130 V). Cada devanado lleva su
corriente nominal: 60/120 = 0.5 A y 60/10 = 6 A. Comprobación: la potencia con las magnitudes de entrada, y la
fórmula de los devanados, S (1 − VL/VH) = 60 VA.

Respuesta del libro: 780 VA.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    S2, VA, VB = 60.0, 120.0, 10.0  # VA, V, V
    IA, IB = S2 / VA, S2 / VB
    V2 = VA + VB
    I1 = IA + IB  # LCK en la toma
    S = V2 * IB
    return {
        'I devanado de 120 V [A]': IA,
        'I devanado de 10 V [A]': IB,
        'V salida [V]': V2,
        'I fuente [A]': I1,
        'S autotransformador [VA]': S,
        'S con la entrada [VA]': VA * I1,
        'S de los devanados [VA]': S * (1 - VA / V2),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 13.67 (Alexander y Sadiku, 3.ª ed., sección 13.6): autotransformador reductor con toma al 40 %.

Autotransformador reductor con la toma al 40 % de las vueltas, 400 V en el primario y una carga de 5 kVA
con fp 1. V2 = 0.4·400 V; I2 = S/V2 e I1 = S/V1.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V1, S = 400.0, 5e3
    V2 = 0.4 * V1
    return {'V2 [V]': V2, 'I2 [A]': S / V2, 'I1 [A]': S / V1}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

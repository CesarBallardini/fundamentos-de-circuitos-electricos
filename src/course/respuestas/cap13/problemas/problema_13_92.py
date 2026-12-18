"""Problema 13.92 (Alexander y Sadiku, 3.ª ed., sección 13.9): transformador de una línea de 4800 V.

Línea de 4800 V (eficaz), 1200 vueltas en el primario y 28 en el secundario, carga de 10 Ω.
V2 = nV1 con n = 28/1200; I2 = V2/10; I1 = nI2; P = V2I2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = 28 / 1200
    V2 = 4800 * n
    I2 = V2 / 10
    return {'V2 [V]': V2, 'I1 [A]': n * I2, 'I2 [A]': I2, 'P [W]': V2 * I2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 13.66 (Alexander y Sadiku, 3.ª ed., sección 13.6): autotransformador elevador 1:4.

Autotransformador elevador 1:4 (relación de tensiones V1:V2) con 420 V en el primario y 120 Ω en el
secundario. V2 = 4·420 V; I2 = V2/120; sin pérdidas, V1I1 = V2I2 e I1 = 4I2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V2 = 4 * 420.0
    I2 = V2 / 120
    return {'V2 [V]': V2, 'I2 [A]': I2, 'I1 [A]': 4 * I2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 13.91 (Alexander y Sadiku, 3.ª ed., sección 13.9): potencia de un transformador de distribución.

Transformador de distribución de 25 000/240 V con 75 A nominales en el primario: S = V1I1 e I2 = S/V2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    S = 25e3 * 75  # VA
    return {'S [kVA]': S / 1e3, 'I2 [A]': S / 240}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

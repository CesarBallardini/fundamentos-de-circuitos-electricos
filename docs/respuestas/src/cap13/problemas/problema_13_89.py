"""Problema 13.89 (Alexander y Sadiku, 3.ª ed., sección 13.9): datos de placa de un transformador de 10 kVA.

Transformador de 240/120 V y 10 kVA: n = V2/V1; corrientes nominales I = S/V en cada lado.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'n': 120 / 240, 'I1 [A]': 10e3 / 240, 'I2 [A]': 10e3 / 120}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

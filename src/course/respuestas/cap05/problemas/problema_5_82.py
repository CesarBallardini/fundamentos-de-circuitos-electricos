"""Problema 5.82 (Alexander y Sadiku, 3.ª ed., sección 5.10): CDA de cinco bits con salida de 0 a 7.75 V.

La salida máxima corresponde a la palabra 11111, 31 escalones: cada escalón (el bit menos significativo)
vale 7.75/31 V, y el bit k pesa 2^k escalones, del más significativo (16) al menos significativo (1).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    lsb = 7.75 / (2**5 - 1)  # 11111 = 31 escalones
    return {'bit menos significativo [V]': lsb, 'pesos del MSB al LSB [V]': [lsb * 2**k for k in range(4, -1, -1)]}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, list):  # una lista se imprime separada por comas
            texto = ', '.join(f'{x:.6g}' for x in valor)
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

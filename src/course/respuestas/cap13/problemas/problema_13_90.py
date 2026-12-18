"""Problema 13.90 (Alexander y Sadiku, 3.ª ed., sección 13.9): vueltas y corrientes de un transformador de 4 kVA.

Transformador de 4 kVA y 2400/240 V con 250 vueltas en el secundario (según el enunciado): n = 0.1,
N1 = N2/n e I = S/V en cada lado.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = 240 / 2400
    N2 = 250
    return {'n': n, 'N2 [vueltas]': N2, 'N1 [vueltas]': N2 / n, 'I1 [A]': 4e3 / 2400, 'I2 [A]': 4e3 / 240}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

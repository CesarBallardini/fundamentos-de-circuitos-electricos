"""Problema 13.85 (Alexander y Sadiku, 3.ª ed., sección 13.9): vueltas del secundario para acoplar un altavoz.

Amplificador de 7.2 kΩ acoplado a un altavoz de 8 Ω con un primario de 3000 vueltas. Acoplamiento:
8/n² = 7200 Ω, n = 1/30; N2 = nN1.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = math.sqrt(8 / 7200)
    return {'N2 [vueltas]': 3000 * n}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

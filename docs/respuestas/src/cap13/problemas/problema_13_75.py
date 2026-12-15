"""Problema 13.75 (Alexander y Sadiku, 3.ª ed., sección 13.7): banco Δ-Y reductor de 4500 a 900 V.

Banco Δ-Y que reduce 4500 V de línea a 900 V de línea, con una carga de 120 kVA. Cada devanado primario
(delta) tiene 4500 V y cada secundario (estrella) 900/√3 V: n = 900/(√3·4500); IL = S/(√3·VL) en cada lado.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    VLp, VLs, S = 4500.0, 900.0, 120e3
    return {'n': VLs / math.sqrt(3) / VLp, 'ILp [A]': S / (math.sqrt(3) * VLp), 'ILs [A]': S / (math.sqrt(3) * VLs)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

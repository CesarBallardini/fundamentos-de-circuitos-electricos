"""Problema 13.54 (Alexander y Sadiku, 3.ª ed., sección 13.5): acoplamiento de un amplificador a un altavoz.

Amplificador con VTh = 10 V y ZTh = 128 Ω acoplado a 8 Ω con un ideal 1:n. 8/n² = 128 da n = 1/4;
I1 = 10/256, I2 = I1/n, V1 = 128·I1 = 5 V y V2 = nV1. Los valores son del mismo tipo que VTh (eficaces si VTh lo
es).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = math.sqrt(8 / 128)
    I1 = 10 / (128 + 8 / n**2)
    V1 = I1 * 8 / n**2
    return {'n': n, 'I1 [A]': I1, 'I2 [A]': I1 / n, 'V1 [V]': V1, 'V2 [V]': n * V1}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema de práctica 1.2 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 8): de una carga exponencial a la corriente.

La carga que entró por un terminal es q = 10 − 10e^(−2t) mC. Su derivada es i = 20e^(−2t) mA (mC/s es mA), que se
evalúa en t = 0.5 s.

Respuesta del libro: i = 7.36 mA.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    t = 0.5  # s
    i = 20 * math.exp(-2 * t)  # mA: dq/dt de q = 10 − 10e^(−2t) mC
    return {'i(0.5 s) [mA]': i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Ejemplo 1.2 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 8): de la carga a la corriente.

La carga que entra por un terminal es q = 5t sen 4πt mC. La corriente es su derivada; por la regla del producto,
i = dq/dt = 5 sen 4πt + 20πt cos 4πt mA, que se evalúa en t = 0.5 s.

Respuesta del libro: i = 10π = 31.42 mA.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    t = 0.5  # s
    # i = dq/dt de q = 5t sen 4πt mC, por la regla del producto
    i = 5 * math.sin(4 * math.pi * t) + 20 * math.pi * t * math.cos(4 * math.pi * t)  # mA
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

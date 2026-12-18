"""Ejemplo 7.9 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 273): integrales con impulsos (propiedad de filtrado).

a) La integral de (t² + 4t − 2)δ(t − 2) entre 0 y 10 vale el resto del integrando en t = 2, que está dentro del
intervalo. b) La de δ(t − 1)e^(−t)cos t + δ(t + 1)e^(−t)sen t sobre toda la recta vale e^(−1)cos 1 − e·sen 1.

Respuesta del libro: a) 10; b) −2.0885 (con los términos 0.1988 y 2.2873; la última cifra está truncada: −2.0886).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    a = 2.0**2 + 4.0 * 2.0 - 2.0
    b = math.exp(-1.0) * math.cos(1.0) + math.exp(1.0) * math.sin(-1.0)
    return {'a)': a, 'b)': b}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

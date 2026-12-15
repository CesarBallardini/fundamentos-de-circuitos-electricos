"""Ejemplo 1.5 (Alexander y Sadiku, 3.ª ed., sección 1.5, pp. 12–13): la misma corriente con dos leyes.

Por el terminal + de un elemento entra i = 5 cos 60πt A. Se pide la potencia p = v·i en t = 3 ms para
a) v = 3i (un resistor de 3 Ω) y b) v = 3 di/dt (un inductor de 3 H), con di/dt = −300π sen 60πt A/s.

Respuesta del libro: a) p = 53.48 W (75 cos² 0.18π da 53.47 W); b) p = −6.396 kW.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    t = 3e-3  # s
    i = 5 * math.cos(60 * math.pi * t)  # A
    di_dt = -300 * math.pi * math.sin(60 * math.pi * t)  # A/s
    p_a = (3 * i) * i  # a) v = 3i
    p_b = (3 * di_dt) * i  # b) v = 3 di/dt
    return {'a) p [W]': p_a, 'b) p [kW]': p_b / 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

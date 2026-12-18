"""Problema 13.2 (Alexander y Sadiku, 3.ª ed., sección 13.2): otras tres bobinas acopladas en serie.

Bobinas de 10, 12 y 8 H en serie, con mutuas de 6 H (10–12), 6 H (12–8) y 4 H (10–8). Los puntos de las
dos primeras están a la izquierda y el de la de 8 H a la derecha: la corriente entra por el punto en las dos
primeras (+M entre ellas) y sale por el de la tercera (−M con cada una de las otras). L = ΣL + 2Σ(±M).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    s = (1, 1, -1)  # +1 si la corriente entra por el punto: 10 H, 12 H, 8 H
    L = 10 + 12 + 8 + 2 * (s[0] * s[1] * 6 + s[1] * s[2] * 6 + s[0] * s[2] * 4)  # H
    return {'L [H]': L}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

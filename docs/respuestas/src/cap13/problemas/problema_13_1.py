"""Problema 13.1 (Alexander y Sadiku, 3.ª ed., sección 13.2): tres bobinas acopladas en serie.

Bobinas de 6, 8 y 10 H en serie, con mutuas de 4 H (6–8), 5 H (8–10) y 2 H (6–10). Los puntos están a la
izquierda en la de 6 H y en la de 10 H, y a la derecha en la de 8 H: con la corriente de izquierda a derecha, entra
por el punto en la primera y en la tercera y sale por él en la segunda. L = ΣL + 2Σ(±M): una mutua suma si la
corriente entra (o sale) por los dos puntos del par, y resta si no.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    s = (1, -1, 1)  # +1 si la corriente entra por el punto: 6 H, 8 H, 10 H
    L = 6 + 8 + 10 + 2 * (s[0] * s[1] * 4 + s[1] * s[2] * 5 + s[0] * s[2] * 2)  # H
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

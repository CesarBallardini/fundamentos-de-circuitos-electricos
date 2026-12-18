"""Problema 6.50 (Alexander y Sadiku, 3.ª ed., sección 6.5): dos ramas serie de inductores en paralelo.

Una rama de 16 mH en serie con 14 mH, en paralelo con otra de 24 mH en serie con 36 mH. Cada rama suma, y las dos
ramas en paralelo dan producto sobre suma.
"""

import sys


def paralelo(*inductancias):
    """Inductancia equivalente de inductores en paralelo."""
    return 1.0 / sum(1.0 / x for x in inductancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Leq [mH]': paralelo(16.0 + 14.0, 24.0 + 36.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

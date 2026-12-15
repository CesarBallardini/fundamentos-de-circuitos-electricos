"""Problema 6.56 (Alexander y Sadiku, 3.ª ed., sección 6.5): red de inductores iguales con arcos.

Figura 6.78, todos iguales a L. Los arcos son cables que unen tres puntos de cada lado con su terminal: entre los
terminales hay una L arriba y un camino de tres L en paralelo, una L y otras tres L en paralelo. L/3 + L + L/3 =
5L/3 en paralelo con L. Se calcula con L = 1.
"""

import sys


def paralelo(*inductancias):
    """Inductancia equivalente de inductores en paralelo."""
    return 1.0 / sum(1.0 / x for x in inductancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    camino = paralelo(1.0, 1.0, 1.0) + 1.0 + paralelo(1.0, 1.0, 1.0)
    return {'Leq/L': paralelo(1.0, camino)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

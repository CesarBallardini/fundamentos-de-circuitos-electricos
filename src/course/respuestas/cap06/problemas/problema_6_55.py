"""Problema 6.55 (Alexander y Sadiku, 3.ª ed., sección 6.5): dos redes de inductores iguales.

Figura 6.77, todos los inductores iguales a L. a) L en serie hasta un nodo con dos L en serie (2L) y L ∥ L (L/2)
a la referencia: 2L ∥ L/2 = 0.4L, más L. b) El marco es un solo nodo F; cada terminal tiene dos L hacia F y una L
une los terminales: L/2 + L/2 por el marco, en paralelo con la L central. Se calcula con L = 1.
"""

import sys


def paralelo(*inductancias):
    """Inductancia equivalente de inductores en paralelo."""
    return 1.0 / sum(1.0 / x for x in inductancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    lado = paralelo(1.0 + 1.0, paralelo(1.0, 1.0))
    return {
        'a) Leq/L': 1.0 + lado,
        'b) Leq/L': paralelo(1.0, paralelo(1.0, 1.0) + paralelo(1.0, 1.0)),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

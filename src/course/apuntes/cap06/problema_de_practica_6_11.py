"""Problema de práctica 6.11 (Alexander y Sadiku, 3.ª ed., sección 6.5, p. 232): inductancia de una escalera.

Figura 6.32: entre los terminales, 50 mH; en el conductor superior, 20 mH hasta un nodo con 40 mH a tierra, 100 mH
hasta otro con 30 mH a tierra, y 40 mH en serie con 20 mH al final. Se reduce desde el extremo opuesto.

Respuesta del libro: 25 mH.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""

    def paralelo(a, b):
        return a * b / (a + b)

    L1 = paralelo(40.0 + 20.0, 30.0)  # mH
    L2 = paralelo(100.0 + L1, 40.0)  # mH
    Leq = paralelo(20.0 + L2, 50.0)  # mH
    return {'L1 [mH]': L1, 'L2 [mH]': L2, 'Leq [mH]': Leq}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

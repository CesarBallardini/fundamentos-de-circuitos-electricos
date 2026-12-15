"""Problema 6.52 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductancia equivalente de la figura 6.74.

Figura 6.74: entre los terminales, 5 H en paralelo con la rama [10 H ∥ (4 H + 6 H)] + 3 H + 7 H. El paralelo vale
5 H, la rama 15 H, y 15 H ∥ 5 H.
"""

import sys


def paralelo(*inductancias):
    """Inductancia equivalente de inductores en paralelo."""
    return 1.0 / sum(1.0 / x for x in inductancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Leq [H]': paralelo(5.0, paralelo(10.0, 4.0 + 6.0) + 3.0 + 7.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

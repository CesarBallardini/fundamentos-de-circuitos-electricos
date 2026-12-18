"""Problema 6.51 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductancia equivalente de la figura 6.73.

Figura 6.73: 10 mH entre a y b, en paralelo con 25 mH en serie con el grupo 60 ∥ 20 ∥ 30 mH. El grupo vale 10 mH;
25 + 10 = 35 mH en paralelo con 10 mH.
"""

import sys


def paralelo(*inductancias):
    """Inductancia equivalente de inductores en paralelo."""
    return 1.0 / sum(1.0 / x for x in inductancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Leq [mH]': paralelo(10.0, 25.0 + paralelo(60.0, 20.0, 30.0))}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

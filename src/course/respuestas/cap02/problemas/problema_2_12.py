"""Problema 2.12 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK recorriendo los elementos.

Figura 2.76, con el conductor inferior como referencia y nodos a, b, c y d: 20 V (+ en a), 25 V (− en a, + en b),
10 V (+ en b, − en c), v1 (+ en c), v2 (+ en c, − en d), 15 V (+ en b, − en d) y v3 (+ en d). Recorriendo los
elementos desde la referencia se obtiene la tensión de cada nodo, y de ellas, v1, v2 y v3.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    a = 20.0  # tensiones de nodo respecto de la referencia, V
    b = a + 25.0
    c = b - 10.0
    d = b - 15.0
    return {'v1 [V]': c, 'v2 [V]': c - d, 'v3 [V]': d}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 1.19 (Alexander y Sadiku, 3.ª ed., sección 1.6): corriente I de la rama derecha.

Figura 1.30, dos nodos: el de arriba y el de abajo. Una fuente de 4 A sube (9 V, + arriba); el elemento central
lleva 1 A hacia abajo con 9 V; la rama derecha lleva I hacia abajo por un elemento de 3 V (+ arriba) en serie con
una fuente de 6 V (+ arriba). LCK en el nodo de arriba: lo que entra, 4 A, sale por las otras dos ramas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    entra = 4.0  # A, de la fuente
    centro = 1.0  # A, hacia abajo por el elemento central
    return {'I [A]': entra - centro}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

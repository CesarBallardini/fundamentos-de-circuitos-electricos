"""Problema 2.7 (Alexander y Sadiku, 3.ª ed., sección 2.3): ramas y nodos de un circuito.

Figura 2.71: fuente de 12 V, resistores de 1 Ω, 8 Ω, 4 Ω y 5 Ω y fuente de 2 A. Nodos: a, el borne + de la
fuente con el 1 Ω; b, la unión 1 Ω–8 Ω–4 Ω; c, la unión 4 Ω–5 Ω–2 A; 0, el conductor inferior. Una rama por
elemento.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ramas = [('a', '0'), ('a', 'b'), ('b', '0'), ('b', 'c'), ('c', '0'), ('c', '0')]  # 12 V, 1, 8, 4, 5 Ω, 2 A
    return {'ramas': len(ramas), 'nodos': len({nodo for rama in ramas for nodo in rama})}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

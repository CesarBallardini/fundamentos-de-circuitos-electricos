"""Problema 2.6 (Alexander y Sadiku, 3.ª ed., sección 2.3): ramas y nodos de una estrella de seis puntas.

Figura 2.70: los nodos son los ocho puntos marcados: T y B, los vértices superior e inferior; UL, UR, LL y LR,
los cruces con las líneas horizontales; L y R, los cruces laterales. Las cuatro puntas laterales sin punto son
esquinas dentro de una rama. Una rama es cada camino entre dos nodos; el conductor exterior une T con B.
"""

import sys

RAMAS = [
    ('T', 'UL'), ('UL', 'L'), ('L', 'LL'), ('LL', 'LR'), ('LR', 'R'), ('R', 'UR'), ('UR', 'T'),  # hacia arriba
    ('L', 'UL'), ('UL', 'UR'), ('UR', 'R'), ('L', 'LL'), ('LL', 'B'), ('R', 'LR'), ('LR', 'B'),  # hacia abajo
    ('T', 'B'),  # conductor exterior
]  # fmt: skip


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    n = len({nodo for rama in RAMAS for nodo in rama})
    b = len(RAMAS)
    return {'ramas': b, 'nodos': n, 'lazos independientes': b - n + 1}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 2.5 (Alexander y Sadiku, 3.ª ed., sección 2.3): nodos, ramas y lazos de un grafo.

Figura 2.69, en una grilla: x = 0…3 a lo ancho; y = 0 abajo, 1 en el techo de los tres cuadros y 2 en el vértice
del triángulo. El primer y el tercer cuadro tienen una diagonal; el triángulo se apoya sobre el segundo y el tercero
y una línea vertical baja desde su vértice. Cada segmento entre dos vértices es una rama; todo vértice del dibujo
es un nodo, incluida la esquina inferior izquierda. Los lazos independientes resultan de l = b − n + 1.
"""

import sys

# Cada rama, por las coordenadas (x, y) de sus dos extremos.
RAMAS = [
    ((0, 0), (1, 0)), ((1, 0), (2, 0)), ((2, 0), (3, 0)),
    ((0, 1), (1, 1)), ((1, 1), (2, 1)), ((2, 1), (3, 1)),
    ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((2, 0), (2, 1)), ((3, 0), (3, 1)),
    ((0, 1), (1, 0)), ((2, 1), (3, 0)),
    ((1, 1), (2, 2)), ((2, 2), (3, 1)), ((2, 1), (2, 2)),
]  # fmt: skip


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    n = len({vertice for rama in RAMAS for vertice in rama})
    b = len(RAMAS)
    return {'nodos': n, 'ramas': b, 'lazos independientes': b - n + 1}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

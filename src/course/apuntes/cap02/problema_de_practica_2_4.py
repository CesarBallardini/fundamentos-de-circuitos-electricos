"""Problema de práctica 2.4 (Alexander y Sadiku, 3.ª ed., sección 2.3, p. 37): ramas, nodos y lazos de un circuito.

Figura 2.14: resistores de 1 Ω y 2 Ω a la izquierda, un resistor de 5 Ω arriba, y a la derecha una fuente de 10 V y
un resistor de 4 Ω. Cada elemento es una rama, descrita por los dos nodos que une: 1 arriba a la izquierda, 2 arriba
a la derecha y 3 toda la línea inferior. Dos ramas están en paralelo si unen el mismo par de nodos.

Respuesta del libro: 5 ramas y 3 nodos; 1 Ω y 2 Ω en paralelo; 4 Ω y la fuente de 10 V en paralelo.
"""

import sys

RAMAS = {
    'resistor de 1 Ω': ('1', '3'),
    'resistor de 2 Ω': ('1', '3'),
    'resistor de 5 Ω': ('1', '2'),
    'fuente de 10 V': ('2', '3'),
    'resistor de 4 Ω': ('2', '3'),
}


def resolver():
    """Las magnitudes pedidas (sin unidad: son cantidades) y los pares de ramas en paralelo."""
    b = len(RAMAS)
    n = len({nodo for rama in RAMAS.values() for nodo in rama})
    nombres = list(RAMAS)
    paralelos = [
        f'{x} y {y}' for k, x in enumerate(nombres) for y in nombres[k + 1 :] if set(RAMAS[x]) == set(RAMAS[y])
    ]
    return {'ramas': b, 'nodos': n, 'lazos independientes': b - n + 1, 'en paralelo': '; '.join(paralelos)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

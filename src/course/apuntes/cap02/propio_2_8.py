"""Ejemplo propio 2.8 (apuntes del capítulo 2, sección 2.3): topología de una red de tres barras.

La red tiene un generador Vs entre la barra 1 y tierra (nodo 0), tres líneas R12, R23 y R13 entre las barras, y dos
cargas R2 y R3 de las barras 2 y 3 a tierra. Cada rama se describe por los dos nodos que une; l = b − n + 1 da los
lazos independientes, con todas las líneas y con R13 abierta. Dos ramas están en paralelo si unen el mismo par de
nodos, y en serie si comparten un nodo al que no llega ninguna otra rama.

Resultado de los apuntes: 6 ramas, 4 nodos, 3 lazos (2 con R13 abierta), ningún par en serie ni en paralelo.
"""

import sys

RAMAS = {
    'Vs': ('1', '0'),
    'R12': ('1', '2'),
    'R23': ('2', '3'),
    'R13': ('1', '3'),
    'R2': ('2', '0'),
    'R3': ('3', '0'),
}


def lazos(ramas):
    """Lazos independientes, l = b − n + 1."""
    nodos = {nodo for rama in ramas.values() for nodo in rama}
    return len(ramas) - len(nodos) + 1


def resolver():
    """Las cantidades pedidas (sin unidad)."""
    nodos = {nodo for rama in RAMAS.values() for nodo in rama}
    nombres = list(RAMAS)
    pares = [(x, y) for k, x in enumerate(nombres) for y in nombres[k + 1 :]]
    en_paralelo = sum(set(RAMAS[x]) == set(RAMAS[y]) for x, y in pares)
    grado = {nodo: sum(nodo in rama for rama in RAMAS.values()) for nodo in nodos}
    en_serie = sum(grado[nodo] == 2 for nodo in nodos)  # un nodo con sólo dos ramas las pone en serie
    sin_r13 = {nombre: rama for nombre, rama in RAMAS.items() if nombre != 'R13'}
    return {
        'ramas': len(RAMAS),
        'nodos': len(nodos),
        'lazos independientes': lazos(RAMAS),
        'lazos sin R13': lazos(sin_r13),
        'pares en paralelo': en_paralelo,
        'pares en serie': en_serie,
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

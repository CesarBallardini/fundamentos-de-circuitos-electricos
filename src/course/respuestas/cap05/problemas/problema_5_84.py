"""Problema 5.84 (Alexander y Sadiku, 3.ª ed., sección 5.10): CDA de escalera R-2R de cuatro bits.

Figura 5.103 con Rf = 12 kΩ, R = 10 kΩ y bits de 1 V: cada bit entra por 2R a un nodo de la columna de R
(a, b, c, d); la columna baja a tierra por un último R y su nodo superior a es la entrada inversora del
amplificador. Por superposición, con a a 0 V, los pesos son 1/2, 21/85, 10/85 y 4/85 (expresión de a), que el
programa escribe como texto). Los pesos binarios 1/2, 1/4, 1/8 y 1/16 sólo valen si el último resistor es 2R.
b) Se resuelven por análisis nodal las palabras 1011 y 0101, con el R de la figura (copias f1, f2) y con 2R al
final (copias d1, d2). La palabra de b) se imprime con seis bits [0101]: se toma la de cuatro.
"""

import sys

import numpy as np


def nodal(elementos):
    """Análisis nodal modificado de un circuito de cd con amplificadores operacionales.

    Cada elemento es una tupla: ('R', a, b, ohm); ('V', a, b, volt), con va − vb = volt; ('I', a, b, amp), que
    sale del nodo a y entra al nodo b; ('OA', p, n, o), amplificador ideal: vp = vn, sin corriente por las
    entradas; ('AO', p, n, o, A, Ri, Ro), modelo de ganancia finita: Ri entre las entradas y la fuente A·(vp − vn)
    detrás de Ro. El nodo '0' es la referencia. Incógnitas: las tensiones de nodo, la corriente de cada fuente de
    tensión y la corriente io que cada amplificador entrega por su salida. Ecuaciones: la LCK de cada nodo
    (corrientes que salen), va − vb = volt en cada fuente y, en cada amplificador, vp − vn = 0 (ideal) o
    A·(vp − vn) − Ro·io − vo = 0. Devuelve {nodo: tensión} y {'i(o)': io} para cada amplificador.
    """
    # Los nodos, en orden de aparición: dos terminales por elemento, tres por amplificador.
    nodos = dict.fromkeys(x for tipo, *datos in elementos for x in datos[: 3 if tipo in ('OA', 'AO') else 2])
    nodos.pop('0', None)  # la referencia no es una incógnita
    k = {x: j for j, x in enumerate(nodos)}
    ramas = [e for e in elementos if e[0] in ('V', 'OA', 'AO')]  # cada una agrega una incógnita: su corriente
    tam = len(nodos) + len(ramas)
    M = np.zeros((tam, tam + 1))  # matriz ampliada: la última columna es el lado derecho

    def sumar(fila, columna, valor):
        """Suma valor en M[fila, columna]; la referencia ('0') no tiene fila ni columna."""
        if '0' not in (fila, columna):
            M[k.get(fila, fila), k.get(columna, columna)] += valor

    def conductancia(a, b, g):
        """Suma la conductancia g entre los nodos a y b."""
        sumar(a, a, g)
        sumar(b, b, g)
        sumar(a, b, -g)
        sumar(b, a, -g)

    for tipo, *datos in elementos:
        if tipo == 'R':
            conductancia(datos[0], datos[1], 1 / datos[2])
        elif tipo == 'I':
            sumar(datos[0], tam, -datos[2])  # la corriente sale de a y entra a b
            sumar(datos[1], tam, datos[2])
        elif tipo == 'AO':
            conductancia(datos[0], datos[1], 1 / datos[4])  # Ri entre las entradas
    for j, (tipo, a, b, *resto) in enumerate(ramas, start=len(nodos)):
        if tipo == 'V':
            sumar(a, j, 1.0)  # la corriente de la fuente sale de a por dentro de ella
            sumar(b, j, -1.0)
            sumar(j, a, 1.0)  # va − vb = volt
            sumar(j, b, -1.0)
            sumar(j, tam, resto[0])
        else:
            o = resto[0]
            ganancia = 1.0 if tipo == 'OA' else resto[1]
            sumar(o, j, -1.0)  # io entra al nodo de salida
            sumar(j, a, ganancia)  # ideal: vp − vn = 0
            sumar(j, b, -ganancia)
            if tipo == 'AO':  # A·(vp − vn) − Ro·io − vo = 0
                sumar(j, j, -resto[3])
                sumar(j, o, -1.0)
    x = np.linalg.solve(M[:, :tam], M[:, tam])
    v = {'0': 0.0, **dict(zip(nodos, x[: len(nodos)].tolist(), strict=True))}
    for j, (tipo, *datos) in enumerate(ramas, start=len(nodos)):
        if tipo != 'V':
            v[f'i({datos[2]})'] = float(x[j])
    return v


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    f1 = nodal(
        [
            ('R', 'a', 'o', 12e3),
            ('OA', '0', 'a', 'o'),
            ('R', 'd', '0', 1e4),
            ('V', 'x0', '0', 1.0),
            ('R', 'x0', 'a', 2e4),
            ('R', 'a', 'b', 1e4),
            ('V', 'x1', '0', 0.0),
            ('R', 'x1', 'b', 2e4),
            ('R', 'b', 'c', 1e4),
            ('V', 'x2', '0', 1.0),
            ('R', 'x2', 'c', 2e4),
            ('R', 'c', 'd', 1e4),
            ('V', 'x3', '0', 1.0),
            ('R', 'x3', 'd', 2e4),
        ]
    )
    f2 = nodal(
        [
            ('R', 'a', 'o', 12e3),
            ('OA', '0', 'a', 'o'),
            ('R', 'd', '0', 1e4),
            ('V', 'x0', '0', 0.0),
            ('R', 'x0', 'a', 2e4),
            ('R', 'a', 'b', 1e4),
            ('V', 'x1', '0', 1.0),
            ('R', 'x1', 'b', 2e4),
            ('R', 'b', 'c', 1e4),
            ('V', 'x2', '0', 0.0),
            ('R', 'x2', 'c', 2e4),
            ('R', 'c', 'd', 1e4),
            ('V', 'x3', '0', 1.0),
            ('R', 'x3', 'd', 2e4),
        ]
    )
    d1 = nodal(
        [
            ('R', 'a', 'o', 12e3),
            ('OA', '0', 'a', 'o'),
            ('R', 'd', '0', 2e4),
            ('V', 'x0', '0', 1.0),
            ('R', 'x0', 'a', 2e4),
            ('R', 'a', 'b', 1e4),
            ('V', 'x1', '0', 0.0),
            ('R', 'x1', 'b', 2e4),
            ('R', 'b', 'c', 1e4),
            ('V', 'x2', '0', 1.0),
            ('R', 'x2', 'c', 2e4),
            ('R', 'c', 'd', 1e4),
            ('V', 'x3', '0', 1.0),
            ('R', 'x3', 'd', 2e4),
        ]
    )
    d2 = nodal(
        [
            ('R', 'a', 'o', 12e3),
            ('OA', '0', 'a', 'o'),
            ('R', 'd', '0', 2e4),
            ('V', 'x0', '0', 0.0),
            ('R', 'x0', 'a', 2e4),
            ('R', 'a', 'b', 1e4),
            ('V', 'x1', '0', 1.0),
            ('R', 'x1', 'b', 2e4),
            ('R', 'b', 'c', 1e4),
            ('V', 'x2', '0', 0.0),
            ('R', 'x2', 'c', 2e4),
            ('R', 'c', 'd', 1e4),
            ('V', 'x3', '0', 1.0),
            ('R', 'x3', 'd', 2e4),
        ]
    )
    return {
        'a) −Vo (figura)': (
            r'$\dfrac{R_f}{R}\left(\dfrac{V_1}{2}+\dfrac{21V_2}{85}+\dfrac{10V_3}{85}+' r'\dfrac{4V_4}{85}\right)$'
        ),
        'b) −Vo 1011, figura [V]': -f1['o'],
        'b) −Vo 0101, figura [V]': -f2['o'],
        'b) −Vo 1011, con 2R al final [V]': -d1['o'],
        'b) −Vo 0101, con 2R al final [V]': -d2['o'],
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

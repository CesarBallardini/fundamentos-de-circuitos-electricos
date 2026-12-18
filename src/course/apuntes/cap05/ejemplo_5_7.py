"""Ejemplo 5.7 (Alexander y Sadiku, 3.ª ed., sección 5.7, pp. 188–189): diseño de vo = −5v1 + 3v2.

Diseño 1, un amplificador (figura 5.24): v1 por R1 a la entrada inversora n, R2 de n a la salida o; v2 por
R3 a la entrada no inversora p, R4 de p a tierra. El camino inversor da R2/R1 = 5; el no inversor amplifica
por 1 + R2/R1 = 6 lo que llega a p, que debe ser v2/2: R3 = R4. Diseño 2, dos amplificadores (figura 5.25):
un inversor de v2 con R3 y 3R3 da va = −3v2, y un sumador con 5R1 para va, R1 para v1 y 5R1 de
realimentación da vo = −(va + 5v1). Con R1 = 10 kΩ y R3 = 20 kΩ se comprueban los dos diseños con
v1 = 1 V y v2 = 2 V (datos supuestos), para los que vo debe valer −5 + 6 = 1 V.

Respuesta del libro: R1 = 10 kΩ, R2 = 50 kΩ, R3 = R4 = 20 kΩ (diseño 1); R1 = 10 kΩ, R3 = 20 kΩ (diseño 2).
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
    R1, R2, R3, R4 = 10e3, 5 * 10e3, 20e3, 20e3  # diseño 1: R2 = 5 R1 y R3 = R4
    d1 = nodal(
        [
            ('V', 'x1', '0', 1.0),
            ('V', 'x2', '0', 2.0),
            ('R', 'x1', 'n', 10e3),
            ('R', 'n', 'o', 50e3),
            ('R', 'x2', 'p', 20e3),
            ('R', 'p', '0', 20e3),
            ('OA', 'p', 'n', 'o'),
        ]
    )
    d2 = nodal(
        [
            ('V', 'x1', '0', 1.0),
            ('V', 'x2', '0', 2.0),
            ('R', 'x2', 'n1', 20e3),
            ('R', 'n1', 'a', 60e3),
            ('OA', '0', 'n1', 'a'),
            ('R', 'a', 'n2', 50e3),
            ('R', 'x1', 'n2', 10e3),
            ('R', 'n2', 'o', 50e3),
            ('OA', '0', 'n2', 'o'),
        ]
    )
    return {
        'R1 [kΩ]': R1 * 1e-3,
        'R2 [kΩ]': R2 * 1e-3,
        'R3 [kΩ]': R3 * 1e-3,
        'R4 [kΩ]': R4 * 1e-3,
        'vo con un amplificador [V]': d1['o'],
        'va con dos amplificadores [V]': d2['a'],
        'vo con dos amplificadores [V]': d2['o'],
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

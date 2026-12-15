"""Ejemplo 5.8 (Alexander y Sadiku, 3.ª ed., sección 5.7, pp. 189–190): amplificador de instrumentación.

Figura 5.26: v1 y v2 van a las entradas no inversoras de A1 y A2; entre sus salidas vo1 y vo2 está la serie
R3, R4, R3, con las entradas inversoras de A1 y A2 en los nodos a y b; A3 es un amplificador de diferencia
(R1 en cada entrada, R2 de realimentación y a tierra). Como va = v1, vb = v2 y las entradas no toman corriente,
la corriente (v1 − v2)/R4 recorre las tres resistencias, y vo2 − vo1 = (1 + 2R3/R4)(v2 − v1). El libro pide
demostrar la fórmula; aquí se la compara con el análisis nodal del circuito completo con R1 = 10 kΩ,
R2 = 20 kΩ, R3 = 10 kΩ, R4 = 2 kΩ, v1 = 1 V y v2 = 1.1 V (datos supuestos).

Respuesta del libro: vo = (R2/R1)(1 + 2R3/R4)(v2 − v1).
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
    R1, R2, R3, R4, v1, v2 = 10e3, 20e3, 10e3, 2e3, 1.0, 1.1  # datos supuestos
    v = nodal(
        [
            ('V', 'x1', '0', 1.0),
            ('V', 'x2', '0', 1.1),
            ('OA', 'x1', 'a', 'o1'),
            ('OA', 'x2', 'b', 'o2'),
            ('R', 'o1', 'a', 10e3),
            ('R', 'a', 'b', 2e3),
            ('R', 'b', 'o2', 10e3),
            ('R', 'o1', 'n3', 10e3),
            ('R', 'n3', 'o', 20e3),
            ('R', 'o2', 'p3', 10e3),
            ('R', 'p3', '0', 20e3),
            ('OA', 'p3', 'n3', 'o'),
        ]
    )
    return {
        'vo': r'$\dfrac{R_2}{R_1}\left(1+\dfrac{2R_3}{R_4}\right)(v_2-v_1)$',
        'vo por la fórmula [V]': R2 / R1 * (1 + 2 * R3 / R4) * (v2 - v1),
        'vo por análisis nodal [V]': v['o'],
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

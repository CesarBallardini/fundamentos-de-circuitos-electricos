"""Problema 5.77 (Alexander y Sadiku, 3.ª ed., sección 5.9): el problema 5.48 con un LM324.

El circuito del problema 5.48 (figura 5.80: puente de 10 kΩ y 30 kΩ arriba y 40 kΩ y 60 kΩ abajo, excitado
con 5 mV, que alimenta por 20 kΩ un amplificador de diferencia con 80 kΩ) con un LM324.
ngspice no trae el macromodelo del LM324: se usa un modelo lineal con su ganancia típica de hoja de datos,
A = 10⁵ (100 V/mV), y las resistencias del 741, Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro.
El desvío se mide respecto del amplificador ideal (copia i, sólo en Python y Octave).
El libro pide PSpice; aquí se simula con ngspice (la pestaña SPICE).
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
    v = nodal(
        [
            ('V', 'l', '0', 5e-3),
            ('R', 'l', 't', 1e4),
            ('R', 't', '0', 3e4),
            ('R', 'l', 'b', 4e4),
            ('R', 'b', '0', 6e4),
            ('R', 't', 'n', 2e4),
            ('R', 'n', 'o', 8e4),
            ('R', 'b', 'p', 2e4),
            ('R', 'p', '0', 8e4),
            ('AO', 'p', 'n', 'o', 1e5, 2e6, 50.0),
        ]
    )
    i = nodal(
        [
            ('V', 'l', '0', 5e-3),
            ('R', 'l', 't', 1e4),
            ('R', 't', '0', 3e4),
            ('R', 'l', 'b', 4e4),
            ('R', 'b', '0', 6e4),
            ('R', 't', 'n', 2e4),
            ('R', 'n', 'o', 8e4),
            ('R', 'b', 'p', 2e4),
            ('R', 'p', '0', 8e4),
            ('OA', 'p', 'n', 'o'),
        ]
    )
    return {'vo [mV]': v['o'] * 1e3, 'desvío del ideal [ppm]': (v['o'] / i['o'] - 1) * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

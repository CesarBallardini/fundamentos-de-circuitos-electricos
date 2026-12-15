"""Problema 5.18 (Alexander y Sadiku, 3.ª ed., sección 5.4): equivalente de Thevenin de un inversor.

Figura 5.57: inversor (2 mV por 2 kΩ a la entrada inversora n, 10 kΩ de realimentación) con 8 kΩ de carga;
12 kΩ van de la salida o al terminal a, y el terminal b es tierra. La salida ideal es una fuente de tensión, así
que VTh es la tensión de a en vacío (copia v), RTh la tensión de a con la fuente anulada y 1 A inyectado en a
(copia t), y p la potencia en 20 kΩ conectados entre a y b (copia c).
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
            ('V', 's', '0', 2e-3),
            ('R', 's', 'n', 2e3),
            ('R', 'n', 'o', 1e4),
            ('R', 'o', '0', 8e3),
            ('OA', '0', 'n', 'o'),
            ('R', 'o', 'a', 12e3),
        ]
    )
    t = nodal(
        [
            ('V', 's', '0', 0.0),
            ('R', 's', 'n', 2e3),
            ('R', 'n', 'o', 1e4),
            ('R', 'o', '0', 8e3),
            ('OA', '0', 'n', 'o'),
            ('R', 'o', 'a', 12e3),
            ('I', '0', 'a', 1.0),
        ]
    )
    c = nodal(
        [
            ('V', 's', '0', 2e-3),
            ('R', 's', 'n', 2e3),
            ('R', 'n', 'o', 1e4),
            ('R', 'o', '0', 8e3),
            ('OA', '0', 'n', 'o'),
            ('R', 'o', 'a', 12e3),
            ('R', 'a', '0', 20e3),
        ]
    )
    return {'VTh [mV]': v['a'] * 1e3, 'RTh [kΩ]': (t['a'] / 1.0) * 1e-3, 'p [nW]': (c['a'] ** 2 / 20e3) * 1e9}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

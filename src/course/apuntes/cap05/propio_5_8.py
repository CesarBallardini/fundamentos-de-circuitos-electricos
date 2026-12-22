"""Ejemplo propio 5.8 (apuntes del capítulo 5, sección 5.10): el shunt medido con un amplificador de instrumentación.

v1 = 2 V y v2 = 2.075 V llegan por conductores de 50 Ω y 20 Ω a las entradas no inversoras p1 y p2 de los
amplificadores 1 y 2 (entradas inversoras n1, n2; salidas o1, o2); R = 25 kΩ de o1 a n1 y de n2 a o2, RG de n1 a n2;
restador de cuatro R: o1 a la entrada inversora a, o2 a la no inversora b (Rb de b a tierra), salida o.
a) RG para una ganancia de 40; b) con el modelo del 741, y el amplificador de diferencia de la sección 5.7 con los
conductores en serie con R1 y R3; c) Rb 1 % bajo.

Resultado de los apuntes: a) RG = 1282 Ω, vo1 = 0.5375 V, vo2 = 3.5375 V, vo = 3.000 V; b) 2.99937 V con el 741;
el amplificador de diferencia da 2.9823 V y 11.6 mV sólo con el modo común; c) Acm = −0.00503, 78.0 dB, 10.1 mV.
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
    R = 25e3
    RG = 2 * R / (40 - 1)

    def ai(v1, v2, rb):
        """El AI con amplificadores ideales y los conductores."""
        return nodal(
            [
                ('V', 'x1', '0', v1),
                ('V', 'x2', '0', v2),
                ('R', 'x1', 'p1', 50.0),
                ('R', 'x2', 'p2', 20.0),
                ('OA', 'p1', 'n1', 'o1'),
                ('OA', 'p2', 'n2', 'o2'),
                ('OA', 'b', 'a', 'o'),
                ('R', 'o1', 'n1', R),
                ('R', 'n1', 'n2', RG),
                ('R', 'n2', 'o2', R),
                ('R', 'o1', 'a', R),
                ('R', 'a', 'o', R),
                ('R', 'o2', 'b', R),
                ('R', 'b', '0', rb),
            ]
        )

    def ai_741(v1, v2, rb):
        """El AI con el modelo del 741 en los tres amplificadores."""
        return nodal(
            [
                ('V', 'x1', '0', v1),
                ('V', 'x2', '0', v2),
                ('R', 'x1', 'p1', 50.0),
                ('R', 'x2', 'p2', 20.0),
                ('AO', 'p1', 'n1', 'o1', 2e5, 2e6, 50.0),
                ('AO', 'p2', 'n2', 'o2', 2e5, 2e6, 50.0),
                ('AO', 'b', 'a', 'o', 2e5, 2e6, 50.0),
                ('R', 'o1', 'n1', R),
                ('R', 'n1', 'n2', RG),
                ('R', 'n2', 'o2', R),
                ('R', 'o1', 'a', R),
                ('R', 'a', 'o', R),
                ('R', 'o2', 'b', R),
                ('R', 'b', '0', rb),
            ]
        )

    def diferencia(v1, v2):
        """El amplificador de diferencia de la sección 5.7 con los conductores en serie con R1 y R3."""
        return nodal(
            [
                ('V', 'x1', '0', v1),
                ('V', 'x2', '0', v2),
                ('R', 'x1', 'a', 5050.0),
                ('R', 'a', 'o', 200e3),
                ('R', 'x2', 'b', 5020.0),
                ('R', 'b', '0', 200e3),
                ('OA', 'b', 'a', 'o'),
            ]
        )['o']

    a = ai(2.0, 2.075, R)
    rb = 0.99 * R
    c2, G = ai(0.0, 1.0, rb)['o'], -ai(1.0, 0.0, rb)['o']
    Ad, Acm = (c2 + G) / 2, c2 - G
    return {
        'a) RG [Ω]': RG,
        'a) vo1 [V]': a['o1'],
        'a) vo2 [V]': a['o2'],
        'a) vo [V]': a['o'],
        'b) vo con el 741 [V]': ai_741(2.0, 2.075, R)['o'],
        'b) vo del diferencial con conductores [V]': diferencia(2.0, 2.075),
        'b) modo común del diferencial con conductores [mV]': diferencia(2.0, 2.0) * 1e3,
        'c) Acm': Acm,
        'c) CMRR [dB]': 20 * np.log10(Ad / abs(Acm)),
        'c) modo común [mV]': ai(2.0, 2.0, rb)['o'] * 1e3,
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

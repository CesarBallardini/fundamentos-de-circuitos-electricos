"""Ejemplo propio 5.5 (apuntes del capítulo 5, sección 5.7): medición de corriente con un shunt y modo común.

Shunt de 0.75 mΩ con 100 A: v1 = 2 V y v2 = 2.075 V respecto de la tierra de la electrónica. Amplificador de
diferencia: v1 por R1 = 5 kΩ a la entrada inversora a, R2 = 200 kΩ de a a la salida o; v2 por R3 = 5 kΩ a la
entrada no inversora b, R4 de b a tierra. a) R4 = 200 kΩ; b) R4 = 198 kΩ; c) el error en amperes (3 V ↔ 100 A).

Planteo: análisis nodal; los coeficientes de v2 y v1 salen de dos resoluciones con una sola fuente unitaria.

Resultado de los apuntes: a) vo = 3.000 V; b) coeficiente de v2 = 39.9901, Ad = 39.995, Acm = −0.00985,
CMRR = 4060 (72.2 dB), vo = 2.97956 V, −19.70 mV sólo con el modo común; c) −0.66 A.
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

    def salida(v1, v2, r4):
        """La salida vo del amplificador de diferencia, por análisis nodal."""
        return nodal(
            [
                ('V', 'x1', '0', v1),
                ('V', 'x2', '0', v2),
                ('R', 'x1', 'a', 5e3),
                ('R', 'a', 'o', 200e3),
                ('R', 'x2', 'b', 5e3),
                ('R', 'b', '0', r4),
                ('OA', 'b', 'a', 'o'),
            ]
        )['o']

    R4 = 198e3
    c2 = salida(0.0, 1.0, R4)  # coeficiente de v2
    G = -salida(1.0, 0.0, R4)  # coeficiente de v1, con el signo cambiado
    Ad, Acm = (c2 + G) / 2, c2 - G
    cmrr = Ad / abs(Acm)
    modo_comun = salida(2.0, 2.0, R4)
    return {
        'a) vo [V]': salida(2.0, 2.075, 200e3),
        'b) coeficiente de v2': c2,
        'b) Ad': Ad,
        'b) Acm': Acm,
        'b) CMRR': cmrr,
        'b) CMRR en dB [dB]': 20 * np.log10(cmrr),
        'b) vo [V]': salida(2.0, 2.075, R4),
        'b) vo por el modo común [mV]': modo_comun * 1e3,
        'c) error [A]': modo_comun * 100 / 3,  # escala: 3 V por 100 A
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

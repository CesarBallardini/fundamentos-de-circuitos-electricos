"""Ejemplo propio 5.7 (apuntes del capítulo 5, sección 5.8): cadena de medición de corriente de un relé.

El transformador auxiliar es una fuente de corriente de 5√2 mA de pico que entra al nodo b, con el resistor de
carga Rb = 100 Ω de b a tierra. Etapa 1: R1 = 20 kΩ de b a la entrada inversora n1, Rf = 10 kΩ de n1 a la salida o1
(canal de protección). Etapa 2: 10 kΩ de o1 a n2, 200 kΩ de n2 a o2 (canal de medición). Entradas no inversoras a
tierra. Lineales hasta ±10 V.

Planteo: análisis nodal con amplificadores ideales a corriente nominal y con 20 veces la nominal, y con el modelo
del 741 en las dos etapas.

Resultado de los apuntes: vb = 0.7036 V, protección −0.352 V, medición 7.036 V; con 20 veces la nominal, 14.07 V,
−7.036 V y 140.7 V (satura); límites lineales 1.42 y 28.4 veces la nominal; con el 741, 7.0351 V.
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

    def ideal(i_pico):
        """La cadena con amplificadores ideales."""
        return nodal(
            [
                ('I', '0', 'b', i_pico),
                ('R', 'b', '0', 100.0),
                ('R', 'b', 'n1', 20e3),
                ('R', 'n1', 'o1', 10e3),
                ('OA', '0', 'n1', 'o1'),
                ('R', 'o1', 'n2', 10e3),
                ('R', 'n2', 'o2', 200e3),
                ('OA', '0', 'n2', 'o2'),
            ]
        )

    def con_741(i_pico):
        """La cadena con el modelo del 741 en las dos etapas."""
        return nodal(
            [
                ('I', '0', 'b', i_pico),
                ('R', 'b', '0', 100.0),
                ('R', 'b', 'n1', 20e3),
                ('R', 'n1', 'o1', 10e3),
                ('AO', '0', 'n1', 'o1', 2e5, 2e6, 50.0),
                ('R', 'o1', 'n2', 10e3),
                ('R', 'n2', 'o2', 200e3),
                ('AO', '0', 'n2', 'o2', 2e5, 2e6, 50.0),
            ]
        )

    nominal = 5e-3 * np.sqrt(2)
    nom, falla = ideal(nominal), ideal(20 * nominal)
    return {
        'vb [V]': nom['b'],
        'protección [V]': nom['o1'],
        'medición [V]': nom['o2'],
        'vb con 20 veces [V]': falla['b'],
        'protección con 20 veces [V]': falla['o1'],
        'medición con 20 veces sin saturar [V]': falla['o2'],
        'límite del canal de medición': 10 / nom['o2'],
        'límite del canal de protección': 10 / abs(nom['o1']),
        'medición con el 741 [V]': con_741(nominal)['o2'],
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

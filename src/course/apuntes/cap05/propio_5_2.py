"""Ejemplo propio 5.2 (apuntes del capítulo 5, sección 5.5): no inversor real con carga.

vi = 0.5 V en la entrada no inversora p; R1 = 10 kΩ de la entrada inversora n a tierra, Rf = 90 kΩ de n a la
salida o, carga RL = 2 kΩ de o a tierra. Modelo del 741: A = 2×10⁵, Ri = 2 MΩ, Ro = 50 Ω.

Planteo: análisis nodal modificado con el amplificador ideal y con el modelo; sin carga, para la resistencia de
salida; con A = 10⁵ y A = 10³, para la sensibilidad.

Resultado de los apuntes: ideal, vo = 5 V e io = 2.55 mA; modelo, vo = 4.999742 V, vd = 25.6 µV,
vo/vi = 9.999485, resistencia de entrada de unos 39 GΩ, vo sin carga = 4.999749 V (resistencia de salida de unos
2.5 mΩ); vo/vi = 9.998970 con A = 10⁵ y 9.898 con A = 10³.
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
    vi = 0.5
    ideal = nodal(
        [
            ('V', 'p', '0', 0.5),
            ('R', 'n', '0', 10e3),
            ('R', 'n', 'o', 90e3),
            ('R', 'o', '0', 2e3),
            ('OA', 'p', 'n', 'o'),
        ]
    )

    def con_carga(ganancia):
        """El circuito con la carga y el modelo de ganancia dada."""
        return nodal(
            [
                ('V', 'p', '0', 0.5),
                ('R', 'n', '0', 10e3),
                ('R', 'n', 'o', 90e3),
                ('R', 'o', '0', 2e3),
                ('AO', 'p', 'n', 'o', ganancia, 2e6, 50.0),
            ]
        )

    m = con_carga(2e5)
    s = nodal(
        [('V', 'p', '0', 0.5), ('R', 'n', '0', 10e3), ('R', 'n', 'o', 90e3), ('AO', 'p', 'n', 'o', 2e5, 2e6, 50.0)]
    )
    vd = vi - m['n']
    return {
        'vo ideal [V]': ideal['o'],
        'io ideal [mA]': ideal['i(o)'] * 1e3,
        'vo [V]': m['o'],
        'vd [µV]': vd * 1e6,
        'vo/vi': m['o'] / vi,
        'Rin [GΩ]': vi / (vd / 2e6) / 1e9,
        'vo sin carga [V]': s['o'],
        'Rout [mΩ]': (s['o'] - m['o']) / (m['o'] / 2e3) * 1e3,
        'vo/vi con A de 1e5': con_carga(1e5)['o'] / vi,
        'vo/vi con A de 1e3': con_carga(1e3)['o'] / vi,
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

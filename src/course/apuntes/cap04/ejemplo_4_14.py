"""Ejemplo 4.14 (Alexander y Sadiku, 3.ª ed., sección 4.9, pp. 153–154): Thevenin y Norton con fuentes de prueba.

Figura 4.31: la fuente de 5 A inyecta en el nodo l, del que baja un resistor de 4 Ω (vx, + arriba); un resistor
de 2 Ω y, en paralelo, la fuente controlada 2vx (+ a la derecha) unen l con el nodo m; de m baja un resistor de 6 Ω
y sale otro de 2 Ω hasta el terminal a; b es la referencia. La fuente controlada impone vm − vl = 2vl.
Como el barrido de cd del libro, en dos puntos: con una fuente de corriente de prueba Ip en a (0 y 1 A), v_a es una
recta de ordenada VTh y pendiente RTh; con una fuente de tensión de prueba Vp (0 y 1 V), la corriente que sale por a
es una recta de ordenada IN y pendiente −GN.

Respuesta del libro: VTh = 20 V, RTh = 6 Ω; del gráfico, IN = 3.335 A y GN = 0.17 S (exactos: 10/3 A y 1/6 S).
"""

import sys

import numpy as np


def circuito():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('I', '0', 'l', 5.0),
        ('R', 'l', '0', 4.0),
        ('R', 'l', 'm', 2.0),
        ('E', 'm', 'l', {'l': 2.0}),
        ('R', 'm', '0', 6.0),
        ('R', 'm', 'a', 2.0),
    ]


def nodal(elementos):
    """Tensiones de nodo y corrientes de las fuentes de tensión, por análisis nodal modificado.

    Cada elemento es (tipo, a, b, valor[, nombre]) y '0' es la referencia: 'R' resistor de valor ohm; 'I' fuente de
    corriente que sale del nodo a y entra al b; 'V' fuente de tensión con v_a − v_b = valor, cuya corriente (de a a b
    por dentro de la fuente) se devuelve como 'i(nombre)'; 'E' fuente de tensión y 'F' fuente de corriente (de a a b)
    dependientes, de valor Σ ganancia·control con valor = {control: ganancia}, donde un control es un nodo (su
    tensión) o 'i(nombre)'. Se escribe la LCK en cada nodo y una ecuación por fuente de tensión, y se resuelve.
    """
    nodos = list(dict.fromkeys(n for e in elementos for n in e[1:3] if n != '0'))
    fuentes = [f'i({e[4] if len(e) > 4 else k})' for k, e in enumerate(elementos) if e[0] in 'VE']
    indice = {x: j for j, x in enumerate(nodos + fuentes)}
    n = len(indice)
    A = np.zeros((n + 1, n + 1))  # la fila y la columna n son la referencia: se descartan al resolver
    z = np.zeros(n + 1)
    fila = len(nodos)
    for tipo, a, b, valor, *_ in elementos:
        ia, ib = indice.get(a, n), indice.get(b, n)
        if tipo == 'R':
            g = 1.0 / valor
            A[ia, ia] += g
            A[ib, ib] += g
            A[ia, ib] -= g
            A[ib, ia] -= g
        elif tipo == 'I':
            z[ia] -= valor
            z[ib] += valor
        elif tipo == 'F':
            for x, g in valor.items():
                A[ia, indice[x]] += g
                A[ib, indice[x]] -= g
        else:  # 'V' o 'E': su corriente es una incógnita más y su ecuación, una fila más
            A[ia, fila] += 1.0
            A[ib, fila] -= 1.0
            A[fila, ia] += 1.0
            A[fila, ib] -= 1.0
            if tipo == 'V':
                z[fila] = valor
            else:
                for x, g in valor.items():
                    A[fila, indice[x]] -= g
            fila += 1
    x = np.linalg.solve(A[:n, :n], z[:n])
    return {'0': 0.0, **{nombre: float(x[j]) for nombre, j in indice.items()}}


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    c = circuito()
    v = [nodal([*c, ('I', '0', 'a', ip)])['a'] for ip in (0.0, 1.0)]  # fuente de corriente de prueba Ip
    i = [nodal([*c, ('V', 'a', '0', vp, 'vp')])['i(vp)'] for vp in (0.0, 1.0)]  # fuente de tensión de prueba Vp
    return {'VTh [V]': v[0], 'RTh [Ω]': v[1] - v[0], 'IN [A]': i[0], 'GN [S]': i[0] - i[1]}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

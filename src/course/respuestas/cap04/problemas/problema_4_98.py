"""Problema 4.98 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia del 40 Ω de un puente.

Puente del problema de práctica 4.18 (figura 4.66), con N como referencia: 20 Ω de T a L, 30 Ω de T a N, 60 Ω
de L a B, 40 Ω de B a N, el galvanómetro de 14 Ω de T a B y la batería de 16 V entre L y N. La figura no marca la
polaridad de la batería: se da el módulo de la corriente. Análisis nodal en los vértices del galvanómetro.
"""

import sys

import numpy as np


def circuito():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('V', 'l', '0', 16.0),
        ('R', 't', 'l', 20.0),
        ('R', 't', '0', 30.0),
        ('R', 'l', 'b', 60.0),
        ('R', 'b', '0', 40.0),
        ('R', 't', 'b', 14.0),
    ]


def nodal(elementos):
    """Tensiones de nodo y corrientes de las fuentes de tensión, por análisis nodal modificado.

    Cada elemento es (tipo, a, b, valor[, nombre]) y '0' es la referencia: 'R' resistor de valor ohm; 'I' fuente de
    corriente que sale del nodo a y entra al b; 'V' fuente de tensión con v_a − v_b = valor, cuya corriente (de a a b
    por dentro de la fuente) se devuelve como 'i(nombre)'. Se escribe la LCK en cada nodo y una ecuación por fuente
    de tensión, y se resuelve el sistema.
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
        else:  # 'V': su corriente es una incógnita más y su ecuación, una fila más
            A[ia, fila] += 1.0
            A[ib, fila] -= 1.0
            A[fila, ia] += 1.0
            A[fila, ib] -= 1.0
            z[fila] = valor
            fila += 1
    x = np.linalg.solve(A[:n, :n], z[:n])
    return {'0': 0.0, **{nombre: float(x[j]) for nombre, j in indice.items()}}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v = nodal(circuito())
    i = abs(v['b']) / 40.0
    return {'i 40 Ω [A]': i, 'p 40 Ω [W]': 40.0 * i**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

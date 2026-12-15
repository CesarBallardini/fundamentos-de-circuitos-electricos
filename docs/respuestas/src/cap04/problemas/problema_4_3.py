"""Problema 4.3 (Alexander y Sadiku, 3.ª ed., sección 4.2): puente de cinco resistores iguales.

Figura 4.71: la fuente vs (+ en a) alimenta cinco resistores iguales R: a–d (arriba), a–b, b–tierra, b–d y
d–tierra, por el que baja io con la tensión vo. Análisis nodal en a) vs = 1 V, R = 1 Ω; b) vs = 10 V, R = 1 Ω;
c) vs = 10 V, R = 10 Ω. La linealidad anticipa b) (todo diez veces mayor) y c) (las tensiones dependen sólo de
cocientes de resistencias, así que vo no cambia y las corrientes se dividen por 10).
"""

import sys

import numpy as np


def circuito(vs, r):
    """Elementos (tipo, a, b, valor) de la figura 4.71 con la fuente vs y resistores r."""
    return [
        ('V', 'a', '0', vs),
        ('R', 'a', 'd', r),
        ('R', 'a', 'b', r),
        ('R', 'b', '0', r),
        ('R', 'b', 'd', r),
        ('R', 'd', '0', r),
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
    resultado = {}
    for inciso, vs, r in (('a', 1.0, 1.0), ('b', 10.0, 1.0), ('c', 10.0, 10.0)):
        vo = nodal(circuito(vs, r))['d']
        resultado[f'{inciso}) vo [V]'] = vo
        resultado[f'{inciso}) io [A]'] = vo / r
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

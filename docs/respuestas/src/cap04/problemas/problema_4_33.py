"""Problema 4.33 (Alexander y Sadiku, 3.ª ed., secciones 4.5 y 4.6): dos equivalentes de Thevenin.

Figura 4.101, con el terminal 2 como referencia y n1 como terminal 1: a) 20 V (+ arriba) con 10 Ω hasta n1 y 40 Ω
de n1 a tierra; b) la fuente de 2 A entra a n1; 30 Ω de n1 a tierra y 60 Ω de n1 a la fuente de 30 V (+ arriba).
VTh es la tensión a circuito abierto entre los terminales; RTh, lo que sube esa tensión al inyectar 1 A en
el terminal a con las fuentes encendidas (por linealidad, v_ab = VTh + RTh·i, también con fuentes
dependientes); IN = VTh/RTh.
"""

import sys

import numpy as np


def circuito_a():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('V', 'p', '0', 20.0),
        ('R', 'p', 'n1', 10.0),
        ('R', 'n1', '0', 40.0),
    ]


def circuito_b():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('I', '0', 'n1', 2.0),
        ('R', 'n1', '0', 30.0),
        ('R', 'n1', 's', 60.0),
        ('V', 's', '0', 30.0),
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


def thevenin(elementos, a, b='0'):
    """(VTh, RTh) entre a y b: la tensión a circuito abierto y lo que sube v_ab al inyectar 1 A en a.

    Con las fuentes encendidas, por linealidad v_ab = VTh + RTh·i: el aumento con i = 1 A es RTh, aunque haya
    fuentes dependientes.
    """
    v0 = nodal(elementos)
    v1 = nodal([*elementos, ('I', b, a, 1.0)])
    vth = v0[a] - v0[b]
    return vth, (v1[a] - v1[b]) - vth


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vth_a, rth_a = thevenin(circuito_a(), 'n1')
    vth_b, rth_b = thevenin(circuito_b(), 'n1')
    return {
        'a) RTh [Ω]': rth_a,
        'a) VTh [V]': vth_a,
        'b) RTh [Ω]': rth_b,
        'b) VTh [V]': vth_b,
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

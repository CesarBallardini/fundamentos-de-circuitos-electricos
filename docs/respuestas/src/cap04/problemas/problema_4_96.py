"""Problema 4.96 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): red con una batería y una carga.

Figura 4.151, con el terminal 1 como referencia y los terminales 2, 3 y 4 como n2, n3 y n4: la batería de 9 V con
el + en n4; 10 Ω de n3 a a; 60 Ω de a a c; 10 Ω de c a n2; 8 Ω de a a d; 8 Ω de c a tierra; 10 Ω de n4 a d; 40 Ω
de d a tierra. La carga R va de n3 a n2 (Vo con + en n3). a) Vo = VTh·R/(R + RTh) = 1.8 V; b) la corriente
VTh/(R + RTh) es máxima con R = 0.
VTh es la tensión a circuito abierto entre los terminales; RTh, lo que sube esa tensión al inyectar 1 A en
el terminal a con las fuentes encendidas (por linealidad, v_ab = VTh + RTh·i, también con fuentes
dependientes); IN = VTh/RTh.
"""

import sys

import numpy as np


def circuito():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('V', 'n4', '0', 9.0),
        ('R', 'n3', 'a', 10.0),
        ('R', 'a', 'c', 60.0),
        ('R', 'c', 'n2', 10.0),
        ('R', 'a', 'd', 8.0),
        ('R', 'c', '0', 8.0),
        ('R', 'n4', 'd', 10.0),
        ('R', 'd', '0', 40.0),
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
    vth, rth = thevenin(circuito(), 'n3', 'n2')
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'a) R [Ω]': 1.8 * rth / (vth - 1.8),
        'b) R [Ω]': 0.0,
        'b) i máx [A]': vth / rth,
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

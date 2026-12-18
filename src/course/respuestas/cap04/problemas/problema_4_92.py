"""Problema 4.92 (Alexander y Sadiku, 3.ª ed., sección 4.10): equilibrio de un puente y máxima potencia.

Figura 4.148: 220 V (+ en s); 2 kΩ de s a t; 3 kΩ de t a a; 6 kΩ de t a b; 5 kΩ de a a tierra; 10 kΩ de b a
tierra. Con 10 kΩ el puente está equilibrado (3k·10k = 6k·5k: va = vb). Con 18 kΩ en lugar de 10 kΩ, el equivalente
entre a y b (el 2 kΩ de la fuente entra en RTh) da la carga de máxima potencia R = RTh y p = VTh²/(4RTh).
VTh es la tensión a circuito abierto entre los terminales; RTh, lo que sube esa tensión al inyectar 1 A en
el terminal a con las fuentes encendidas (por linealidad, v_ab = VTh + RTh·i, también con fuentes
dependientes); IN = VTh/RTh.
"""

import sys

import numpy as np


def circuito(r_b):
    """Elementos (tipo, a, b, valor) de la figura 4.148 con r_b de b a tierra."""
    return [
        ('V', 's', '0', 220.0),
        ('R', 's', 't', 2000.0),
        ('R', 't', 'a', 3000.0),
        ('R', 't', 'b', 6000.0),
        ('R', 'a', '0', 5000.0),
        ('R', 'b', '0', r_b),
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
    v = nodal(circuito(10e3))
    vth, rth = thevenin(circuito(18e3), 'a', 'b')
    return {
        'equilibrado': 'sí' if abs(v['a'] - v['b']) < 1e-9 else 'no',
        'VTh con 18 kΩ [V]': vth,
        'R [kΩ]': rth / 1e3,
        'p máx [mW]': vth**2 / (4.0 * rth) * 1e3,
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

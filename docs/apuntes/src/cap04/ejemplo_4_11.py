"""Ejemplo 4.11 (Alexander y Sadiku, 3.ª ed., sección 4.6, pp. 146–147): equivalente de Norton por tres caminos.

Figura 4.39, con b como referencia: a la izquierda, la fuente de 2 A inyecta hacia arriba (de bl a tl) y, en
paralelo, una rama de 4 Ω en serie con 12 V (+ arriba); un resistor de 8 Ω va de tl al terminal a y otro de bl a b;
entre a y b, un resistor de 5 Ω. RN = RTh (1 A de prueba), VTh a circuito abierto e isc con a y b en corto: los
tres caminos coinciden en IN = isc = VTh/RTh.

Respuesta del libro: RN = 4 Ω, IN = isc = 1 A, VTh = 4 V.
"""

import sys

import numpy as np


def circuito():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('I', 'bl', 'tl', 2.0),
        ('R', 'tl', 'x', 4.0),
        ('V', 'x', 'bl', 12.0),
        ('R', 'tl', 'a', 8.0),
        ('R', 'bl', '0', 8.0),
        ('R', 'a', '0', 5.0),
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
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    vth, rth = thevenin(circuito(), 'a')
    isc = nodal([*circuito(), ('V', 'a', '0', 0.0, 'corto')])['i(corto)']  # de a hacia b por el corto
    return {'RN [Ω]': rth, 'IN [A]': vth / rth, 'isc [A]': isc, 'VTh [V]': vth}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

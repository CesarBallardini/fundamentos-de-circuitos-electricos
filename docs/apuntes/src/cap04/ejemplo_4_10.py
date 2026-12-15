"""Ejemplo 4.10 (Alexander y Sadiku, 3.ª ed., sección 4.5, pp. 143–144): resistencia de Thevenin negativa.

Figura 4.35a: una fuente controlada de corriente 2ix (flecha hacia abajo), un resistor de 4 Ω y uno de 2 Ω,
por el que sube ix, en paralelo entre el terminal a (arriba) y b (abajo, la referencia). Sin fuentes
independientes, VTh = 0; RTh es lo que sube v_ab con 1 A inyectado en a. Comprobación: una fuente de 10 V con 9 Ω
entre los terminales (la corriente i sale por a, pasa por el 9 Ω y entra a la fuente por su +), en el circuito
completo y en el equivalente, i = (VTh − 10)/(RTh + 9).

Respuesta del libro: RTh = −4 Ω (VTh = 0); con la carga, i = −2 A en los dos circuitos.
"""

import sys

import numpy as np


def circuito():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('F', 'a', '0', {'i(ix)': 2.0}),
        ('R', 'a', '0', 4.0),
        ('V', '0', 'n', 0.0, 'ix'),
        ('R', 'n', 'a', 2.0),
    ]


def carga():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('R', 'a', 'q', 9.0),
        ('V', 'q', '0', 10.0, 'carga'),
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
    i_circuito = nodal(circuito() + carga())['i(carga)']
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'i con el circuito [A]': i_circuito,
        'i con el equivalente [A]': (vth - 10.0) / (rth + 9.0),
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

"""Problema 4.69 (Alexander y Sadiku, 3.ª ed., sección 4.8): máxima potencia con una resistencia de Thevenin negativa.

Figura 4.135: 100 V (+ en p); 10 kΩ de p a m; 40 kΩ de m a tierra (vo); 22 kΩ de m a n; la fuente dependiente
0.003vo entra a n desde tierra; 30 kΩ de n a tierra; R va de n a tierra. Con los datos impresos RTh resulta
negativa: la potencia VTh²R/(R + RTh)² crece sin límite cerca de R = ∣RTh∣, así que no hay un máximo finito; se da
el valor formal de la fórmula con ∣RTh∣.
VTh es la tensión a circuito abierto entre los terminales; RTh, lo que sube esa tensión al inyectar 1 A en
el terminal a con las fuentes encendidas (por linealidad, v_ab = VTh + RTh·i, también con fuentes
dependientes); IN = VTh/RTh.
"""

import sys

import numpy as np


def circuito():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('V', 'p', '0', 100.0),
        ('R', 'p', 'm', 10000.0),
        ('R', 'm', '0', 40000.0),
        ('R', 'm', 'n', 22000.0),
        ('F', '0', 'n', {'m': 0.003}),
        ('R', 'n', '0', 30000.0),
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
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vth, rth = thevenin(circuito(), 'n')
    return {
        'VTh [V]': vth,
        'RTh [kΩ]': rth / 1e3,
        'R = ∣RTh∣ [kΩ]': abs(rth) / 1e3,
        'p formal VTh²/(4∣RTh∣) [W]': vth**2 / (4.0 * abs(rth)),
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

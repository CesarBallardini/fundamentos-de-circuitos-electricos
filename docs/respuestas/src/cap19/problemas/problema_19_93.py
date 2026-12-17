"""Problema 19.93 (Alexander y Sadiku, 3.ª ed., sección 19.9): amplificador de emisor común con resistor de emisor.

Figura 19.132: transistor con hie = 2000 Ω, hre = 0.00025, hfe = 150 y hoe = 10 µS; Rs = 1000 Ω, RE = 200 Ω sin
desacoplar y carga de 3800 Ω. La red de dos puertos es base-tierra y colector-tierra: su matriz h resulta del análisis
nodal del modelo h del transistor con el resistor de emisor, y después se carga con la fuente y la carga. Av = V2/V1 y
Ai = I2/I1, con I2 la corriente que entra al colector; Zsal es la vista desde la carga con Vs anulada.
"""

import sys

import numpy as np

# Nodos: 1, la base (borne + del puerto 1); 2, el colector (borne + del puerto 2); 3, después del amperímetro Vb que
# mide la corriente de base; 4, entre hie y la fuente hre·Vce; 5, el emisor.
ELEMENTOS = [
    ('Vb', 1, 3),  # amperímetro: i(Vb) = Ib
    ('R1', 3, 4, 2000.0),  # hie
    ('E1', 4, 5, 2, 5, 0.00025),  # hre·Vce
    ('F1', 2, 5, 'Vb', 150),  # hfe·Ib del colector al emisor
    ('R2', 2, 5, 99999.99999999999),  # 1/hoe
    ('R3', 5, 0, 200.0),  # RE
]
PUERTOS = ((1, 0), (2, 0))


def parametros(elementos, puertos, independientes, dependientes, s=0j):
    """Matriz de 2 × 2 de un conjunto de parámetros, por su definición, con el análisis nodal modificado.

    Se fija una variable independiente en 1 y la otra en 0, se resuelve la red y las dos dependientes dan una
    columna. Las variables son 'V1', 'I1', 'V2' e 'I2' ('-I2' e '-I1' en los de transmisión); I1 e I2 entran a
    la red por el borne + de cada puerto. puertos: ((+, −), (+, −)), con nodos enteros (0 es la referencia).
    elementos: (nombre, nodo +, nodo −, …), como en SPICE; la inicial del nombre da el tipo: R, L, C (Ω, H, F)
    o Z (impedancia en Ω); G (…, c, d, g): corriente g·(Vc − Vd) de + a − por dentro; E (…, c, d, k): tensión
    k·(Vc − Vd); F y H (…, 'Vx', k): corriente o tensión k·i(Vx), con i(Vx) la corriente de + a − del
    amperímetro Vx (una fuente de 0 V); O (salida, +, −): amplificador operacional ideal. s = jω (0 en cd).
    """
    n = max(max(e[1 : {'G': 5, 'E': 5, 'O': 4}.get(e[0][0], 3)]) for e in elementos)
    propias = [e[0] for e in elementos if e[0][0] in 'VEHO'] + ['I1', 'I2']  # corrientes incógnita
    col = {nombre: n + 1 + k for k, nombre in enumerate(propias)}
    m = n + 1 + len(propias)
    a = np.zeros((m, m), dtype=complex)  # fila y columna 0: la referencia, que se descarta al final
    fila = n + 1  # después de la LCK de cada nodo, la ecuación de cada corriente propia
    for e in elementos:
        tipo, p, q = e[0][0], e[1], e[2]
        if tipo in 'RLCZ':
            y = s * e[3] if tipo == 'C' else 1 / (s * e[3] if tipo == 'L' else e[3])
            a[np.ix_([p, q], [p, q])] += [[y, -y], [-y, y]]
        elif tipo == 'G':
            a[np.ix_([p, q], [e[3], e[4]])] += [[e[5], -e[5]], [-e[5], e[5]]]
        elif tipo == 'F':
            a[[p, q], col[e[3]]] += [e[4], -e[4]]
        elif tipo == 'O':  # la salida entrega la corriente que haga falta para que V+ = V−
            a[p, col[e[0]]] += 1
            a[fila, [e[2], e[3]]] += [1, -1]
            fila += 1
        else:  # V, E, H: Vp − Vq = 0, k·(Vc − Vd) o k·i(Vx)
            a[[p, q], col[e[0]]] += [1, -1]
            a[fila, [p, q]] += [1, -1]
            if tipo == 'E':
                a[fila, [e[3], e[4]]] += [-e[5], e[5]]
            elif tipo == 'H':
                a[fila, col[e[3]]] -= e[4]
            fila += 1
    for k, (mas, menos) in enumerate(puertos):  # la corriente de cada puerto entra por su borne +
        a[[mas, menos], col[f'I{k + 1}']] += [-1, 1]

    def variable(nombre):  # coeficientes que dan una variable de puerto (o su opuesta)
        v = np.zeros(m, dtype=complex)
        k = int(nombre[-1]) - 1
        if 'V' in nombre:
            v[list(puertos[k])] += [1, -1]
        else:
            v[col[f'I{k + 1}']] = 1
        return -v if nombre[0] == '-' else v

    a[m - 2], a[m - 1] = variable(independientes[0]), variable(independientes[1])
    resultado = np.zeros((2, 2), dtype=complex)
    for j in range(2):
        b = np.zeros(m - 1, dtype=complex)
        b[m - 3 + j] = 1
        x = np.concatenate([[0], np.linalg.solve(a[1:, 1:], b)])  # V0 = 0
        resultado[:, j] = [variable(d) @ x for d in dependientes]
    return resultado


def limpio(x, mayor=0.0):
    """X sin el redondeo: 0 si |x| ≤ 1e-10·mayor, y sin la parte real o imaginaria menor que 1e-11·|x|."""
    x = 0j if abs(x) <= 1e-10 * mayor else complex(x)
    re = 0.0 if abs(x.real) <= 1e-11 * abs(x) else x.real
    im = 0.0 if abs(x.imag) <= 1e-11 * abs(x) else x.imag
    return complex(re + 0.0, im + 0.0) if im else re + 0.0  # float si es real; + 0.0 quita el signo de −0


def entradas(m, *claves):
    """Las cuatro entradas de la matriz m, por filas, con sus claves y sin el redondeo (relativo a la mayor)."""
    mayor = float(np.max(np.abs(m)))
    return {clave: limpio(x, mayor) for clave, x in zip(claves, np.ravel(m), strict=True)}


def ecuaciones_h(h):
    """Las dos ecuaciones de una red h como filas de coeficientes de (V1, I1, V2, I2), igualadas a 0."""
    return [[1, -h[0][0], -h[0][1], 0], [0, -h[1][0], -h[1][1], 1]]


def cargada(red, vs, zs, zl):
    """(V1, I1, V2, I2) de la red con la fuente vs y zs en el puerto 1 y la carga zl en el puerto 2."""
    return np.linalg.solve([*red, [1, zs, 0, 0], [0, 0, 1, zl]], [0, 0, vs, 0])


def zsal(red, zs):
    """Impedancia vista desde el puerto 2 con la fuente anulada (zs en el puerto 1): V2 con 1 A en el puerto 2."""
    return np.linalg.solve([*red, [1, zs, 0, 0], [0, 0, 0, 1]], [0, 0, 0, 1])[2]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    h = parametros(ELEMENTOS, PUERTOS, ('I1', 'V2'), ('V1', 'I2'))  # salida en corto o entrada abierta
    red = ecuaciones_h(h.real)
    V1, I1, V2, I2 = cargada(red, 1.0, 1000.0, 3800.0)  # Vs = 1 V
    return {
        'Av = Vc/Vb': float(V2 / V1),
        'Ai = Ic/Ib': float(I2 / I1),
        'Zent [Ω]': float(V1 / I1),
        'Zsal [Ω]': float(zsal(red, 1000.0)),
        'Vo/Vs': float(V2),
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

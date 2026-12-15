"""Problema 4.15 (Alexander y Sadiku, 3.ª ed., sección 4.3): corriente y potencia del resistor de 3 Ω.

Figura 4.83: la fuente de 20 V tiene el + en t y el − en p, y de p bajan 2 Ω; 1 Ω y la fuente de 2 A van de t a
m; de m bajan 3 Ω (i hacia abajo); 4 Ω unen t con la fuente de 16 V, que tiene el + abajo. La potencia del 3 Ω se
calcula con la corriente total, p = 3i²: no se superpone.
Superposición: cada fuente independiente sola, con las demás apagadas (las de tensión en corto, las de
corriente abiertas) y las dependientes siempre presentes; cada caso se resuelve por análisis nodal.
"""

import sys

import numpy as np


def circuito():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('V', 't', 'p', 20.0),
        ('R', 'p', '0', 2.0),
        ('R', 't', 'm', 1.0),
        ('I', 't', 'm', 2.0),
        ('R', 'm', '0', 3.0),
        ('R', 't', 'q', 4.0),
        ('V', '0', 'q', 16.0),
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


def superposicion(elementos, salida):
    """Aporte de cada fuente independiente a salida(v): esa fuente sola, las demás apagadas (V en corto, I abierta).

    Las fuentes dependientes quedan siempre; las de 0 V (amperímetros) no son fuentes y no se apagan.
    """
    fuentes = [k for k, e in enumerate(elementos) if e[0] in 'VI' and e[3] != 0]
    aportes = []
    for k in fuentes:
        sola = [(*e[:3], 0.0, *e[4:]) if j in fuentes and j != k else e for j, e in enumerate(elementos)]
        aportes.append(salida(nodal(sola)))
    return aportes


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    aportes = superposicion(circuito(), lambda v: v['m'] / 3.0)
    return {
        'i [A]': sum(aportes),
        'i por 20 V [A]': aportes[0],
        'i por 2 A [A]': aportes[1],
        'i por 16 V [A]': aportes[2],
        'p 3 Ω [W]': 3.0 * sum(aportes) ** 2,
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

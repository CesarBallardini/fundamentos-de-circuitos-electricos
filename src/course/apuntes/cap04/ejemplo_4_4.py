"""Ejemplo 4.4 (Alexander y Sadiku, 3.ª ed., sección 4.3, pp. 132–133): superposición con una fuente dependiente.

Figura 4.9, con el nodo inferior de la rama central como referencia: la fuente de 4 A inyecta en el nodo t;
2 Ω de t a q (la rama derecha); la rama central baja de t por 3 Ω hasta m y por 5 Ω (io hacia abajo) hasta la
referencia; de m salen 1 Ω y la fuente controlada 5io (+ del lado del 1 Ω) hasta q; de q baja el 4 Ω hasta s, y la
fuente de 20 V va entre la referencia (+) y s. Superposición: cada fuente independiente sola, con la fuente
dependiente siempre presente; un amperímetro de 0 V mide io.

Respuesta del libro: i'o = 52/17 A, i''o = −60/17 A, io = −8/17 A = −0.4706 A.
"""

import sys

import numpy as np


def circuito():
    """Elementos (tipo, a, b, valor[, nombre]) del circuito; 0 es la referencia."""
    return [
        ('I', '0', 't', 4.0),
        ('R', 't', 'q', 2.0),
        ('R', 't', 'm', 3.0),
        ('R', 'm', 'n', 5.0),
        ('V', 'n', '0', 0.0, 'io'),
        ('R', 'm', 'x', 1.0),
        ('E', 'x', 'q', {'i(io)': 5.0}),
        ('R', 'q', 's', 4.0),
        ('V', '0', 's', 20.0),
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
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    aportes = superposicion(circuito(), lambda v: v['i(io)'])
    return {
        'io [A]': sum(aportes),
        'io por 4 A [A]': aportes[0],
        'io por 20 V [A]': aportes[1],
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

"""Problema 4.89 (Alexander y Sadiku, 3.ª ed., sección 4.10): amperímetro ideal en un puente y reciprocidad.

Figura 4.145: 10 kΩ de t a l, 20 kΩ de t a n, 12 kΩ de l a b y 15 kΩ de n a b (la referencia); la fuente de
12 V va en la diagonal t–b y el amperímetro ideal (un cortocircuito) en lugar de RL, de l a n. En b) se intercambian
la fuente y el amperímetro. Las dos lecturas coinciden, como anticipa el teorema de reciprocidad.
"""

import sys

import numpy as np


def puente():
    """Los cuatro resistores del puente; b es la referencia."""
    return [
        ('R', 't', 'l', 10000.0),
        ('R', 't', 'n', 20000.0),
        ('R', 'l', '0', 12000.0),
        ('R', 'n', '0', 15000.0),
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
    a = nodal([*puente(), ('V', 't', '0', 12.0), ('V', 'l', 'n', 0.0, 'am')])['i(am)']
    b = nodal([*puente(), ('V', 'l', 'n', 12.0), ('V', 't', '0', 0.0, 'am')])['i(am)']
    return {'a) lectura [µA]': abs(a) * 1e6, 'b) lectura [µA]': abs(b) * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

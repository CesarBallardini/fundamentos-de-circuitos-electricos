"""Problema 9.63 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia de entrada de un puente.

8 Ω y −j12 Ω hasta el nodo a de un puente: a–b −j16; a–m 20; b–n 10; m–n 10; m–g j15; n–p 10; g–p −j16
(g es el terminal de abajo). Análisis nodal con 1 A inyectado en el terminal t: ZT es la tensión de t.
"""

import cmath
import math
import sys

import numpy as np


def entrada(ramas, a, b):
    """Impedancia entre los nodos a y b: la tensión de a con 1 A inyectado en a y b de referencia (Y·v = i)."""
    nodos = sorted({n for p, q, _ in ramas for n in (p, q)} - {b})
    k = {n: j for j, n in enumerate(nodos)}
    Y = np.zeros((len(nodos), len(nodos)), dtype=complex)
    for p, q, z in ramas:
        for x, y in ((p, q), (q, p)):
            if x != b:
                Y[k[x], k[x]] += 1 / z
                if y != b:
                    Y[k[x], k[y]] -= 1 / z
    i = np.zeros(len(nodos), dtype=complex)
    i[k[a]] = 1.0
    return complex(np.linalg.solve(Y, i)[k[a]])


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ramas = [
        ('t', 'a', 8 - 12j),
        ('a', 'b', -16j),
        ('a', 'm', 20),
        ('b', 'n', 10),
        ('m', 'n', 10),
        ('m', 'g', 15j),
        ('n', 'p', 10),
        ('g', 'p', -16j),
    ]
    return {'ZT [Ω]': entrada(ramas, 't', 'g')}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

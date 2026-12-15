"""Problema 9.70 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia de un puente.

Puente entre los terminales x y g: x–m 10 + j15; m–g 2; x–n −j10; m–n 5; n–g 8 − j5 Ω. Análisis nodal con
1 A inyectado en x y g de referencia.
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
    ramas = [('x', 'm', 10 + 15j), ('m', 'g', 2), ('x', 'n', -10j), ('m', 'n', 5), ('n', 'g', 8 - 5j)]
    return {'Zeq [Ω]': entrada(ramas, 'x', 'g')}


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

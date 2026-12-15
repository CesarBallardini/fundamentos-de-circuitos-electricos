"""Problema 11.33 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de un trapecio.

Sube de 0 a 5 A en 1 s, queda en 5 A 2 s, baja a 0 en 1 s y queda en 0 2 s; período 6 s: Irms² = (1/6)[2·∫25t² dt de
0 a 1 + 25·2] = (50/3 + 50)/6.
"""

import math
import sys

import numpy as np


def rms_tramos(tramos, periodo):
    """Valor eficaz de una onda polinómica por tramos que cubren un período.

    tramos: [(t0, t1, [c0, c1, …])], con x(t) = c0 + c1·t + … en t0 < t < t1. La integral de x² es exacta: se
    integra el polinomio x² con su primitiva.
    """
    total = 0.0
    for t0, t1, coeficientes in tramos:
        primitiva = (np.polynomial.Polynomial(coeficientes) ** 2).integ()
        total += primitiva(t1) - primitiva(t0)
    return math.sqrt(total / periodo)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Irms = rms_tramos([(0, 1, [0, 5]), (1, 3, [5]), (3, 4, [20, -5]), (4, 6, [0])], 6)
    return {'Irms [A]': Irms}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

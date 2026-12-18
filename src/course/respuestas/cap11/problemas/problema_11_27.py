"""Problema 11.27 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de un diente de sierra.

Diente de sierra que sube de 0 a 5 A en 5 s, período 5 s: i = t, Irms² = (1/5)∫t² dt de 0 a 5 = 25/3.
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
    Irms = rms_tramos([(0, 5, [0, 1])], 5)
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

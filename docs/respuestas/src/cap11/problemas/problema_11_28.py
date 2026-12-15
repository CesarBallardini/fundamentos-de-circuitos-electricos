"""Problema 11.28 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de una rampa y su potencia en 2 Ω.

Rampa de 0 a 8 V en 2 s y 0 V hasta los 5 s, período 5 s: v = 4t, Vrms² = (1/5)∫16t² dt de 0 a 2 = 128/15. Aplicada
a 2 Ω, P = Vrms²/R.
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
    Vrms = rms_tramos([(0, 2, [0, 4]), (2, 5, [0])], 5)
    return {'Vrms [V]': Vrms, 'P 2 Ω [W]': Vrms**2 / 2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 18.68 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía de 50e^(−2|t|) en una banda.

Tensión v = 50e^(−2|t|) V; porcentaje de la energía en 1 Ω entre 1 y 5 rad/s.

Planteo: V = 200/(4 + ω²); W = 2500 ∫ e^(−4|t|) dt = 1250 J; la banda, (1/π) ∫ 40 000/(4 + ω²)² dω entre 1 y 5, da
la fracción (2/π)[arctan 2.5 − arctan 0.5 + 10/29 − 2/5]. Nota: La banda incluye las frecuencias negativas
simétricas (1 < |ω| < 5), como es habitual con la energía de una señal real.

El programa integra con quad: v² en el tiempo y |V|² en la banda.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = 2 * quad(lambda t: (50 * np.exp(-2 * t)) ** 2, 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0]  # señal par
    W_banda = quad(lambda w: (200 / (4 + w**2)) ** 2, 1, 5, epsabs=1e-12, epsrel=1e-10)[0] / np.pi  # V = 200/(4 + ω²)
    return {'W [J]': W, 'porcentaje [%]': 100 * W_banda / W}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

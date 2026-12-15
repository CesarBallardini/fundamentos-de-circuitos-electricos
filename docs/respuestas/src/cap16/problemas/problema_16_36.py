"""Problema 16.36 (Alexander y Sadiku, 3.ª ed., sección 16.4): respuesta al impulso en fracciones simples.

H(s) = 5/(s + 1) − 3/(s + 2) + 6/(s + 4) ya está en fracciones simples; término por término, con
1/(s + a) ⇔ e^(−at):

    h(t) = 5e^(−t) − 3e^(−2t) + 6e^(−4t)
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    residuos = {-1.0: 5.0, -2.0: -3.0, -4.0: 6.0}  # polo: residuo de cada fracción simple

    def h(t):
        """La respuesta al impulso: la suma de los residuos por e^(polo·t)."""
        return sum(k * math.exp(p * t) for p, k in residuos.items())

    return {
        'h(t)': '$5e^{-t} - 3e^{-2t} + 6e^{-4t}$',
        'h(0.5 s)': h(0.5),
        'h(1 s)': h(1.0),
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

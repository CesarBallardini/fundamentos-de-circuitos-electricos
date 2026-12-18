"""Problema 6.47 (Alexander y Sadiku, 3.ª ed., sección 6.4): el resistor que iguala las energías en cd.

Figura 6.70: 5 A sobre 2 Ω y sobre R en paralelo con 160 µF, seguido de 4 mH a la referencia. En cd el inductor
pone el nodo x a 0 V, así que vC = R·iL (iL es la corriente de R). Igualando Cv²/2 = Li²/2 queda C(R iL)² = L iL²,
es decir R = √(L/C).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'R [Ω]': math.sqrt(4e-3 / 160e-6)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

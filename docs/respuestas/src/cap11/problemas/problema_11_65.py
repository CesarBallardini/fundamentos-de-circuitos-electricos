"""Problema 11.65 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia de la carga de un seguidor.

vs = 4 cos 10⁴t V pasa por un pasabajos de 100 kΩ y 1 nF; un seguidor copia la tensión del capacitor sobre
una carga de 50 kΩ. Con ωRC = 1, Vb = Vs/(1 + j); P = Vrms²/50 kΩ, con Vs rms = 4/√2.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega, R, C = 1e4, 100e3, 1e-9
    Vs = 4 / math.sqrt(2)  # V rms
    Vb = Vs / (1 + 1j * omega * R * C)  # el seguidor la copia
    return {'P 50 kΩ [W]': abs(Vb) ** 2 / 50e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 1.34 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía diaria y potencia media.

Figura 1.32: el hogar toma 200 W todo el día, salvo 800 W de 6 a 8 h y 1200 W de 18 a 22 h. La energía es la suma
de potencia por duración de cada escalón, W = Σ P·Δt, y la potencia media del día, W/24 h.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    quiebres = np.array([0.0, 6.0, 8.0, 18.0, 22.0, 24.0])  # h
    potencias = np.array([200.0, 800.0, 200.0, 1200.0, 200.0])  # W en cada escalón
    W = float(potencias @ np.diff(quiebres)) / 1000.0  # kWh
    return {'a) W [kWh]': W, 'b) P media [W]': W * 1000.0 / 24.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 7.83 (Alexander y Sadiku, 3.ª ed., sección 7.9): un circuito RC que mide la velocidad de un caballo.

120 V, un interruptor, 34 MΩ y 15 µF en serie; el interruptor se cierra al partir el caballo y se abre al cruzar
la meta de una pista de 4 km, con el capacitor cargado a 85.6 V. v = 120(1 − e^(−t/τ)) da
t = τ·ln[120/(120 − 85.6)], y la velocidad es 4 km/t.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tau = 34e6 * 15e-6
    t = tau * math.log(120.0 / (120.0 - 85.6))
    return {
        'τ [s]': tau,
        't [s]': t,
        'velocidad [m/s]': 4000.0 / t,
        'velocidad [km/h]': 4000.0 / t * 3.6,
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

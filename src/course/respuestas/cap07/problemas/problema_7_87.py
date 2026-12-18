"""Problema 7.87 (Alexander y Sadiku, 3.ª ed., sección 7.9): resistor de descarga de la bobina de un motor.

Un generador de 120 V alimenta, por un interruptor, la bobina de un motor (50 H y 100 Ω); un resistor de descarga
de 400 Ω está en paralelo con el motor. En régimen la bobina lleva 120/100 A; al abrirse el interruptor esa
corriente pasa por 100 + 400 Ω con τ = L/R. Se da el módulo: en 400 Ω la corriente invierte su sentido.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0 = 120.0 / 100.0
    tau = 50.0 / (100.0 + 400.0)
    return {'τ [s]': tau, 'i 400 Ω en 100 ms [A]': i0 * math.exp(-0.1 / tau)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

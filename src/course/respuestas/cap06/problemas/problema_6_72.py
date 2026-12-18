"""Problema 6.72 (Alexander y Sadiku, 3.ª ed., sección 6.6): dos integradores en cascada.

Figura 6.89: 1 V cd sobre dos integradores en cascada (10 kΩ con 2 µF y 20 kΩ con 0.5 µF), descargados. El
primero da una rampa, v1 = −t/(R1C1) = −50t V, y el segundo una parábola, vo = −(1/R2C2)∫v1 dt = 2500t² V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    t = 1.5e-3  # s
    pendiente = -1 / (10e3 * 2e-6)  # V/s, salida del primer integrador
    vo = -1 / (20e3 * 0.5e-6) * pendiente * t**2 / 2  # V
    return {'vo(1.5 ms) [mV]': vo * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

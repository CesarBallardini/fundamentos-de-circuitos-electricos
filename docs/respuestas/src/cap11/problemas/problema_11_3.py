"""Problema 11.3 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia promedio de un RC en paralelo.

La fuente 40 cos 2000t V alimenta 60 Ω en paralelo con 90 µF. P = ½Re(V I*) con I = V/Z; sólo el resistor
consume, así que P = ½·40²/60.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vm, omega = 40.0, 2000.0  # V (pico), rad/s
    R, C = 60.0, 90e-6  # Ω, F
    Z = 1 / (1 / R + 1j * omega * C)
    I_fuente = Vm / Z
    return {'P [W]': 0.5 * (Vm * I_fuente.conjugate()).real}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

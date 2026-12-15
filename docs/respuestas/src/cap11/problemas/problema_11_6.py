"""Problema 11.6 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia del resistor de 50 Ω.

is = 6 cos 1000t A entra al nodo a. De a baja la rama de 50 Ω y 40 µF (−j25 Ω), por la que circula ix; de a
sale también una fuente de tensión controlada de 20ix (+ en a) hacia el nodo b, del que bajan 20 mH (j20 Ω) y
10 Ω en serie. Fasores de pico: ix = Va/(50 − j25), Vb = Va − 20ix y la LCK en a, 6 = ix + Vb/(10 + j20).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is, omega = 6.0, 1000.0  # A (pico), rad/s
    Z1 = 50 + 1 / (1j * omega * 40e-6)  # rama de 50 Ω y 40 µF
    Z2 = 10 + 1j * omega * 20e-3  # rama de 20 mH y 10 Ω
    # LCK en a con ix = Va/Z1 y Vb = Va − 20·ix: Is = Va/Z1 + (Va − 20·Va/Z1)/Z2
    Va = Is / (1 / Z1 + (1 - 20 / Z1) / Z2)
    ix = Va / Z1
    return {'P 50 Ω [W]': 0.5 * abs(ix) ** 2 * 50}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

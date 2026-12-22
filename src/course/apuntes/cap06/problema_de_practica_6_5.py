"""Problema de práctica 6.5 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 222): energía de dos capacitores en cd.

Figura 6.13: fuente de 10 V, 1 kΩ hasta el nodo a; de a bajan 10 µF a tierra; de a al nodo b, 3 kΩ en paralelo
con 20 µF; de b, 6 kΩ a tierra. En cd los capacitores se abren y queda la serie 1 + 3 + 6 kΩ: el de 10 µF tiene la
tensión de a y el de 20 µF, la del resistor de 3 kΩ.

Respuesta del libro: 405 µJ y 90 µJ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i = 10.0 / (1e3 + 3e3 + 6e3)  # A
    v10 = 10.0 - 1e3 * i  # V, tensión del nodo a (capacitor de 10 µF)
    v20 = 3e3 * i  # V, tensión del resistor de 3 kΩ (capacitor de 20 µF)
    return {
        'i [mA]': i * 1e3,
        'v 10 µF [V]': v10,
        'v 20 µF [V]': v20,
        'w 10 µF [µJ]': 0.5 * 10e-6 * v10**2 * 1e6,
        'w 20 µF [µJ]': 0.5 * 20e-6 * v20**2 * 1e6,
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

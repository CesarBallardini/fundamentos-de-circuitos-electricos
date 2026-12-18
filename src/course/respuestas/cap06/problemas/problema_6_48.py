"""Problema 6.48 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente y tensión en cd.

Figura 6.71: 5 mA sobre 30 kΩ; un inductor de 2 mH lleva a un nodo con 6 µF y 20 kΩ a la referencia. En cd el
inductor es un corto y el capacitor un abierto: los 5 mA se reparten entre 30 kΩ y 20 kΩ, que quedan en paralelo;
i es la corriente del de 20 kΩ y v su tensión.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v = 5e-3 * (30e3 * 20e3 / (30e3 + 20e3))  # V, 5 mA sobre 30 kΩ ∥ 20 kΩ
    return {'i [mA]': v / 20e3 * 1e3, 'v [V]': v}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

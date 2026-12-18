"""Problema 4.90 (Alexander y Sadiku, 3.ª ed., sección 4.10): puente de Wheatstone con un potenciómetro.

Figura 4.146: 2 kΩ y 4 kΩ arriba, el potenciómetro de 100 Ω y el sensor Rx = 42.6 Ω abajo. En equilibrio
2k/Rp = 4k/Rx, así que la parte del potenciómetro en el brazo es Rp = Rx/2; la escala es lineal.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    rp = 42.6 * 2e3 / 4e3  # equilibrio: 2k/Rp = 4k/Rx
    return {'R del cursor [Ω]': rp, 'fracción del recorrido': rp / 100.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

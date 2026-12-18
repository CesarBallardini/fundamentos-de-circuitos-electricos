"""Problema 18.64 (Alexander y Sadiku, 3.ª ed., sección 18.7): estaciones de FM en la banda.

Estaciones de FM entre 88 y 108 MHz, separadas 200 kHz.

Planteo: (108 − 88) MHz / 200 kHz = 100.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    f_min, f_max = 88e3, 108e3  # kHz
    separacion = 200.0  # kHz
    return {'estaciones': round((f_max - f_min) / separacion)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

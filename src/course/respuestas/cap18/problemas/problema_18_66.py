"""Problema 18.66 (Alexander y Sadiku, 3.ª ed., sección 18.7): período de muestreo de una señal de TV.

Señal de TV limitada a 4.5 MHz.

Planteo: fs ≥ 2W = 9 MHz, así que Ts ≤ 1/(9 MHz) = 111.1 ns.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = 4.5e6  # Hz, ancho de banda de la señal
    return {'período máximo de muestreo [s]': 1 / (2 * W)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

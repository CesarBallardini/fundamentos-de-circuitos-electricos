"""Problema 11.81 (Alexander y Sadiku, 3.ª ed., sección 11.9): corriente de un secador.

Un secador de 600 W con fp 0.92 atrasado a 120 V rms: P = Vrms Irms fp, así que Irms = P/(Vrms fp).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'I rms [A]': 600 / (120 * 0.92)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

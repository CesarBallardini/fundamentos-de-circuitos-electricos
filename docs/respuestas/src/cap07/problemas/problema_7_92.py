"""Problema 7.92 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): tensión en diente de sierra.

Placas de 4 nF con una tensión en diente de sierra que sube 10 V en 2 ms y baja a 0 en 5 µs. i = C dv/dt: una
onda cuadrada de 20 µA durante la subida y −8 mA durante la bajada, que se repite.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 4e-9  # F
    return {'i subida [µA]': C * 10.0 / 2e-3 * 1e6, 'i bajada [mA]': -C * 10.0 / 5e-6 * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

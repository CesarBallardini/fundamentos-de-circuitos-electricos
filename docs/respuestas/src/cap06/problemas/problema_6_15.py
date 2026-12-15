"""Problema 6.15 (Alexander y Sadiku, 3.ª ed., sección 6.3): energía de dos capacitores en paralelo y en serie.

Capacitores de 20 µF y 30 µF conectados a 100 V, primero en paralelo y luego en serie. En paralelo cada uno tiene
100 V y w = Cv²/2; en serie comparten la carga q = Ceq·100 V y w = q²/(2C).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C1, C2 = 20e-6, 30e-6  # F
    q = C1 * C2 / (C1 + C2) * 100.0  # C, carga común en serie
    return {
        'a) w 20 µF [mJ]': 0.5 * C1 * 100.0**2 * 1e3,
        'a) w 30 µF [mJ]': 0.5 * C2 * 100.0**2 * 1e3,
        'b) w 20 µF [mJ]': q**2 / (2 * C1) * 1e3,
        'b) w 30 µF [mJ]': q**2 / (2 * C2) * 1e3,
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

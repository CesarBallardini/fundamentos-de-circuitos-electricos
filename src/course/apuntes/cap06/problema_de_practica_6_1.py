"""Problema de práctica 6.1 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 220): tensión y energía de un capacitor.

Un capacitor de 3 µF tiene 0.12 mC en una de sus placas. De (6.1), v = q/C; de (6.10), w = q²/(2C), que es también
q·v/2.

Respuesta del libro: 40 V, 2.4 mJ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C, q = 3e-6, 0.12e-3  # F, C
    v = q / C
    w = q**2 / (2 * C)
    return {'v [V]': v, 'w [mJ]': w * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

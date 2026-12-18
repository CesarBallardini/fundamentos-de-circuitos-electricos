"""Problema 2.70 (Alexander y Sadiku, 3.ª ed., sección 2.8): tensiones de un puente con dos referencias.

Figura 2.130: 25 V sobre un puente: 8 kΩ arriba y 12 kΩ abajo hasta a; 15 kΩ arriba y 10 kΩ abajo hasta b.
a) Con la referencia abajo, divisores de tensión. b) Con la referencia en a, se resta va a todas las tensiones de
nodo; vo es la del nodo inferior.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    va = 25.0 * 12.0 / (8.0 + 12.0)
    vb = 25.0 * 10.0 / (15.0 + 10.0)
    return {
        'a) va [V]': va,
        'a) vb [V]': vb,
        'a) vab [V]': va - vb,
        'b) va [V]': 0.0,
        'b) vb [V]': vb - va,
        'b) vo [V]': -va,
        'b) vab [V]': va - vb,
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

"""Problema 2.27 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): divisor de tensión.

Figura 2.91: una fuente de 16 V sobre 4 Ω (con Vo) y 6 Ω en serie. Divisor de tensión.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Vo [V]': 16.0 * 4.0 / (4.0 + 6.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 1.11 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): carga y energía de una batería.

Una batería de 1.2 V entrega 85 mA durante 12 h. Con tensión y corriente constantes, q = I·t y W = V·q.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V = 1.2  # V
    I_bat = 85e-3  # A
    t = 12 * 3600.0  # s
    q = I_bat * t
    return {'q [C]': q, 'W [J]': V * q}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

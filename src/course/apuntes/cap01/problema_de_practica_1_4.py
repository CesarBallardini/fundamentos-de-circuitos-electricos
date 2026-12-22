"""Problema de práctica 1.4 (Alexander y Sadiku, 3.ª ed., sección 1.4, p. 12): la tensión a partir de la energía.

Llevar una carga q del punto a al punto b requiere −30 J (el movimiento entrega energía en lugar de pedirla). Con la
definición (1.3) para una tensión constante, v_ab = w/q, para a) q = 2 C y b) q = −6 C.

Respuesta del libro: a) −15 V, b) 5 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = -30.0  # J, energía necesaria para llevar la carga de a a b
    return {'a) vab [V]': w / 2.0, 'b) vab [V]': w / -6.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

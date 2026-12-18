"""Problema 4.2 (Alexander y Sadiku, 3.ª ed., sección 4.2): escalera alimentada con 1 A y con 1 µA.

Figura 4.70: la fuente de corriente inyecta en el nodo a, del que bajan 8 Ω; 5 Ω de a a b, 6 Ω de b a tierra y
la rama 4 Ω + 2 Ω de b a tierra, con vo sobre el 2 Ω. Con 1 A, dos divisores de corriente llevan la corriente hasta el
2 Ω; por linealidad, con 1 µA la salida es un millón de veces menor: los mismos números, en µV.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r_c = 4.0 + 2.0  # rama de la salida
    r_b = 6.0 * r_c / (6.0 + r_c)  # desde b hacia la derecha
    i_ab = 1.0 * 8.0 / (8.0 + 5.0 + r_b)  # divisor de corriente en a, con 1 A
    i_c = i_ab * 6.0 / (6.0 + r_c)  # divisor de corriente en b
    vo = 2.0 * i_c  # con 1 A, en V
    vo_micro = vo * 1e-6  # con 1 µA, en V (linealidad)
    return {'vo con 1 A [V]': vo, 'vo con 1 µA [µV]': vo_micro / 1e-6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

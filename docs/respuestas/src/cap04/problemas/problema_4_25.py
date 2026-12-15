"""Problema 4.25 (Alexander y Sadiku, 3.ª ed., sección 4.4): un único lazo después de tres transformaciones.

Figura 4.93, con el nodo inferior derecho como referencia: la fuente de 3 A va de tl a bl con 4 Ω en paralelo;
la de 2 A va de tl a tr con 9 Ω en paralelo; la de 6 A va de tr a tierra con 5 Ω en paralelo; 2 Ω de bl a x (vo,
+ en bl) y la fuente de 30 V tiene el + en x. Cada fuente de corriente con su resistor pasa a fuente de tensión en
serie (18 V, 30 V, 12 V) y queda un lazo de 9 + 5 + 2 + 4 = 20 Ω recorrido por i (tl → tr → tierra → x → bl):
9i − 18 + 5i − 30 − 30 + 2i + 4i + 12 = 0.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = (18.0 + 30.0 + 30.0 - 12.0) / (9.0 + 5.0 + 2.0 + 4.0)
    return {'vo [V]': -2.0 * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

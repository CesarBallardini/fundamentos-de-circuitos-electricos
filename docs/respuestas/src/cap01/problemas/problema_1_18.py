"""Problema 1.18 (Alexander y Sadiku, 3.ª ed., sección 1.6): potencia absorbida por cada elemento.

Figura 1.29, nodos 0 (abajo), a, b y c. Fuente de 30 V entre a y 0 (+ en a), de la que salen I = 10 A por el +
hacia el elemento 2; elemento 2 de a a b (10 V, + en a, recorrido por I de a a b); elemento 3 entre b y 0 (20 V,
+ en b, 14 A hacia abajo); elemento 4 de b a c (8 V, + en b) con 4 A que van de c a b; fuente dependiente de
corriente 0.4I entre 0 y c, que empuja la corriente hacia c (12 V, + en c). Convención pasiva: p = v·i si la
corriente entra por el +, p = −v·i si sale por él.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I_c = 10.0  # A, la corriente I del elemento 2
    return {
        'p1 [W]': 30.0 * -I_c,  # I sale por el + de la fuente
        'p2 [W]': 10.0 * I_c,
        'p3 [W]': 20.0 * 14.0,
        'p4 [W]': 8.0 * -4.0,  # los 4 A entran por el −
        'p5 [W]': 12.0 * -(0.4 * I_c),  # 0.4I sale por el +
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

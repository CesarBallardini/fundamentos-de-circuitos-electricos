"""Problema de práctica 2.10 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 49): Rab de una red con diagonales.

Figura 2.39: del terminal a sale un resistor de 8 Ω hasta el nodo x. Desde x: 20 Ω y 5 Ω en paralelo hasta el nodo y,
y 1 Ω de y al nodo z (abajo a la derecha); 20 Ω en diagonal de x a z; 18 Ω en diagonal de x a b y 9 Ω de x al nodo
inferior central, que un conductor une con b; 2 Ω de ese nodo a z.

Respuesta del libro: Rab = 11 Ω.
"""

import sys


def paralelo(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1 / sum(1 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    r_xz = paralelo(paralelo(20, 5) + 1, 20)  # de x a z por arriba y por la diagonal
    r_xb = paralelo(18, 9, r_xz + 2)  # de x a b: tres caminos
    return {'Rab [Ω]': 8 + r_xb}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

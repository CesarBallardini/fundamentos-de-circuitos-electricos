"""Problema 6.64 (Alexander y Sadiku, 3.ª ed., sección 6.5): un inductor que cambia de red.

Figura 6.86: el inductor de 0.5 H pasa en t = 0 de la red de 6 A con 5 Ω (posición A) a la de 12 V con 4 Ω
(posición B). a) En cd el inductor pone en corto el resistor de 5 Ω y lleva los 6 A de la fuente, en sentido
contrario a i. b) La corriente no salta en t = 0 y la LTK de la malla de 12 V da v = 12 − 4i. c) En cd, v = 0.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0 = -6.0  # A, en cd la fuente entera pasa por el inductor, contra el sentido de i
    return {'a) i [A]': i0, 'b) v(0⁺) [V]': 12 - 4 * i0, 'c) v(∞) [V]': 0.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

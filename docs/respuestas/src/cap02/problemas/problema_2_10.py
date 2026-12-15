"""Problema 2.10 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK en tres nodos.

Figura 2.74: tres nodos (T arriba, L a la izquierda, R a la derecha) unidos por cinco ramas. Corrientes, en A:
4 de L a T, i1 de T a L, i2 de T a R, −2 de R a T y 3 de L a R. La LCK en L da i1 y en R da i2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i1 = 4.0 + 3.0  # nodo L: entra i1, salen 4 y 3
    i2 = -2.0 - 3.0  # nodo R: entran 3 e i2, sale −2
    return {'i1 [A]': i1, 'i2 [A]': i2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

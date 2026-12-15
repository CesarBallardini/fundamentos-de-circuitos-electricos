"""Ejemplo 13.5 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 571): el T equivalente de un transformador lineal.

Figura 13.26a: primario de 10 H, secundario de 4 H y M = 2 H, con las dos corrientes que entran por los
puntos. Con (13.45): La = L1 − M, Lb = L2 − M y Lc = M.

Respuesta del libro: La = 8 H, Lb = 2 H, Lc = 2 H.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L1, L2, M = 10.0, 4.0, 2.0
    return {'La [H]': L1 - M, 'Lb [H]': L2 - M, 'Lc [H]': M}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

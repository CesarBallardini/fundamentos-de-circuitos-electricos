"""Problema 4.26 (Alexander y Sadiku, 3.ª ed., sección 4.4): corriente io con dos transformaciones.

Figura 4.94: la fuente de 6 A entra al nodo l, del que bajan 2 Ω; 5 Ω de l a m y, en paralelo, la fuente de 3 A
de l a m; 4 Ω de m a la fuente de 20 V (+ arriba), con io de m hacia la fuente. 6 A ∥ 2 Ω pasa a 12 V con 2 Ω, y
3 A ∥ 5 Ω a 15 V con 5 Ω, que empuja hacia m; queda un lazo de 2 + 5 + 4 Ω con la fuente de 20 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    io = (12.0 + 15.0 - 20.0) / (2.0 + 5.0 + 4.0)
    return {'io [A]': io}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Ejemplo 6.11 (Alexander y Sadiku, 3.ª ed., sección 6.5, p. 232): inductancia equivalente de una red en escalera.

Figura 6.31: desde los terminales, 4 H arriba y 8 H abajo llegan a un inductor de 7 H; en paralelo con él, la
rama de 20 H, 12 H y 10 H en serie. Los tres en serie suman 42 H; en paralelo con 7 H dan 6 H; con 4 H y 8 H en
serie, Leq.

Respuesta del libro: Leq = 18 H.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    rama = 20.0 + 12.0 + 10.0  # H, en serie
    paralelo = 7.0 * rama / (7.0 + rama)
    return {'Leq [H]': 4.0 + paralelo + 8.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

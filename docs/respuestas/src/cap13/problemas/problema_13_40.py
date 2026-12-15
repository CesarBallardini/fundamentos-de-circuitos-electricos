"""Problema 13.40 (Alexander y Sadiku, 3.ª ed., sección 13.5): potencia entregada a través de un transformador ideal.

Fuente vTh = 10 cos 2000t V con RTh = 100 Ω, transformador ideal de relación n = 5 (elevador) y 200 Ω en el
secundario. La carga reflejada es 200/n² = 8 Ω; I1 = 10/108 A de pico y P = ½|I1|²·8.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = 5.0
    I1 = 10 / (100 + 200 / n**2)  # pico
    return {'P [W]': 0.5 * I1**2 * 200 / n**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

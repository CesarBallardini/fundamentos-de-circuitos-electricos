"""Problema 6.20 (Alexander y Sadiku, 3.ª ed., sección 6.3): tres grupos en paralelo, en serie.

Figura 6.54: entre a y b, tres grupos en serie: dos capacitores de 1 µF en paralelo, tres de 2 µF en paralelo y
cuatro de 3 µF en paralelo. Cada grupo suma (2, 6 y 12 µF) y los tres van en serie.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Ceq [µF]': serie(2 * 1.0, 3 * 2.0, 4 * 3.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

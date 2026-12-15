"""Problema 6.14 (Alexander y Sadiku, 3.ª ed., sección 6.3): dos ramas serie en paralelo.

Una rama de 20 pF en serie con 60 pF, en paralelo con otra de 30 pF en serie con 70 pF. Cada rama serie vale
producto sobre suma, y las dos ramas en paralelo se suman.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Ceq [pF]': serie(20.0, 60.0) + serie(30.0, 70.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

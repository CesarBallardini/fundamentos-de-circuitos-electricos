"""Problema 6.21 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitancia equivalente de una escalera.

Figura 6.55 (en µF): 5 en serie, 2 a la referencia, 6 en serie, 3 a la referencia, y al final 4 en serie con 12.
Se reduce desde el extremo: 4 serie 12 = 3; con 3 en paralelo, 6; serie 6, 3; con 2 en paralelo, 5; serie 5.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Ceq [µF]': serie(5.0, 2.0 + serie(6.0, 3.0 + serie(4.0, 12.0)))}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

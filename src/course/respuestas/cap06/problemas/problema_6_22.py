"""Problema 6.22 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitancia equivalente de una red con cables oblicuos.

Figura 6.56 (en µF): los lados oblicuos son cables, así que los dos vértices izquierdos son el terminal a y los
derechos, b. Entre a y b, 40 directo; de a a un nodo ML, 10, 35 y 15 en paralelo; de ML a MR, 20; de MR a b, 10,
5 y 15 en paralelo. El camino vale 60, 20 y 30 en serie (10), en paralelo con 40.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    camino = serie(10.0 + 35.0 + 15.0, 20.0, 10.0 + 5.0 + 15.0)  # µF
    return {'Ceq [µF]': 40.0 + camino}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 6.29 (Alexander y Sadiku, 3.ª ed., sección 6.3): dos redes de capacitores iguales.

Figura 6.61, todos los capacitores iguales a C. a) Nodos T, B, X, Y: T–X, T–B, B–X, X–Y e Y–B. X–Y–B en serie
(C/2) en paralelo con B–X da 1.5C; en serie con T–X, 0.6C; más T–B. b) Un rombo con los vértices laterales unidos
por un cable: dos C en paralelo arriba y dos abajo, en serie. Se calcula con C = 1.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    c = 1.0
    xb = c + serie(c, c)
    return {'a) Ceq/C': c + serie(c, xb), 'b) Ceq/C': serie(c + c, c + c)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 6.17 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitancia equivalente de tres redes.

Figura 6.51 (en F). a) 4 F en serie hasta un nodo con 3 F, 6 F y la rama 12 F–4 F en serie a la referencia.
b) 5 F entre los terminales, en paralelo con 6 F en serie hasta un nodo con 4 F y 2 F a la referencia.
c) 2 F en serie, luego (3 F serie 6 F) en paralelo con 4 F, y 3 F a la referencia, todo en serie.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie (o inductancia de inductores en paralelo)."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) Ceq [F]': serie(4.0, 3.0 + 6.0 + serie(12.0, 4.0)),
        'b) Ceq [F]': 5.0 + serie(6.0, 4.0 + 2.0),
        'c) Ceq [F]': serie(2.0, serie(3.0, 6.0) + 4.0, 3.0),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

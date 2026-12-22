"""Problema de práctica 2.1 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 34): la corriente de un tostador.

El elemento del tostador es un resistor de 12 Ω conectado a 110 V; la ley de Ohm da i = v/R, y la potencia, p = v·i.

Respuesta del libro: i = 9.167 A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v, r = 110.0, 12.0  # V, Ω
    i = v / r
    return {'i [A]': i, 'p [W]': v * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

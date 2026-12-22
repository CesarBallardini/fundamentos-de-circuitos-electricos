"""Problema de práctica 1.6 (Alexander y Sadiku, 3.ª ed., sección 1.5, p. 13): el tiempo que tarda en consumir 30 kJ.

Un elemento de estufa toma 15 A de una línea de 120 V; su potencia es p = v·i, constante, y el tiempo para consumir
w = 30 kJ es t = w/p.

Respuesta del libro: t = 16.667 s.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v, i = 120.0, 15.0  # V, A
    w = 30e3  # J
    p = v * i
    return {'p [W]': p, 't [s]': w / p}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

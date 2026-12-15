"""Problema 1.33 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): carga de un rayo.

Un rayo de 2 kA que dura 3 ms. Con corriente constante, q = I·t.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I_rayo = 2e3  # A
    t = 3e-3  # s
    return {'q [C]': I_rayo * t}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

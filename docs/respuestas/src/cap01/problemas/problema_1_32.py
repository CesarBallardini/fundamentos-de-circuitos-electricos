"""Problema 1.32 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): tiempo que tardan 15 C con 20 μA.

Con corriente constante, t = q/I; el resultado se da en segundos, horas y días.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    t = 15.0 / 20e-6  # s
    return {'t [s]': t, 't [h]': t / 3600.0, 't [días]': t / (24 * 3600.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

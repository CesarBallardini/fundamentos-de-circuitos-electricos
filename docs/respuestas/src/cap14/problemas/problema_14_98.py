"""Problema 14.98 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): f0 de una curva resonante.

Media potencia en 432 y 454 Hz y Q = 20: B = f2 − f1 = 22 Hz y f0 = Q·B. (Los datos no son del todo coherentes:
√(432·454) = 442.9 Hz daría Q = 20.13.)
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    f1, f2, Q = 432, 454, 20
    return {'f0 [Hz]': Q * (f2 - f1)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 5.3 (Alexander y Sadiku, 3.ª ed., sección 5.2): salida en lazo abierto con entradas de distinto signo.

Amplificador sin realimentación, de ganancia A = 2×10⁵, con −20 µV en la entrada inversora (v1) y 30 µV en
la no inversora (v2): vo = A(v2 − v1) = 2×10⁵ · 50 µV. Se supone que la alimentación admite esa salida.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    A, v1, v2 = 2e5, -20e-6, 30e-6  # v1: entrada inversora; v2: no inversora
    return {'vo [V]': A * (v2 - v1)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

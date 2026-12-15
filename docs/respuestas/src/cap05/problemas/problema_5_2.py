"""Problema 5.2 (Alexander y Sadiku, 3.ª ed., sección 5.2): salida en lazo abierto.

Amplificador sin realimentación, de ganancia A = 10⁵, con 10 µV en la entrada inversora (v1) y 20 µV en la no
inversora (v2). En lazo abierto, vo = A·vd con vd = v2 − v1.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    A, v1, v2 = 1e5, 10e-6, 20e-6  # v1: entrada inversora; v2: no inversora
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

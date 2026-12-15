"""Problema 7.89 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): inductancia de un diferenciador RL.

Un RL con R = 200 kΩ diferencia pulsos de 10 µs si τ = L/R < 0.1T, es decir L < 0.1·T·R. Es un problema de
diseño: no lleva netlist.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'L máximo [H]': 0.1 * 10e-6 * 200e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

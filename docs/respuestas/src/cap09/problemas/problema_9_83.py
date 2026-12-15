"""Problema 9.83 (Alexander y Sadiku, 3.ª ed., sección 9.8): un puente de inductancia.

R1 = 1.2 kΩ, R2 = 500 Ω, Ls = 250 mH. El equilibrio R1·jωLx = R2·jωLs da Lx = (R2/R1)·Ls.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, R2, Ls_mH = 1.2e3, 500.0, 250.0
    return {'Lx [mH]': R2 / R1 * Ls_mH}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

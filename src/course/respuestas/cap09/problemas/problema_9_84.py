"""Problema 9.84 (Alexander y Sadiku, 3.ª ed., sección 9.8): el puente de Maxwell.

R1 ∥ Cs y R3 arriba, R2 y Rx + Lx abajo (R1 frente a Rx + Lx); R1 = 40 kΩ, R2 = 1.6 kΩ, R3 = 4 kΩ,
Cs = 0.45 µF. El equilibrio Rx + jωLx = R2·R3·(1/R1 + jωCs) se cumple igualando partes real e imaginaria:
Rx = R2R3/R1 y Lx = R2R3Cs.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, R2, R3, Cs = 40e3, 1.6e3, 4e3, 0.45e-6
    return {'Lx [H]': R2 * R3 * Cs, 'Rx [Ω]': R2 * R3 / R1}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

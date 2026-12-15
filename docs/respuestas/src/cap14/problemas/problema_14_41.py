"""Problema 14.41 (Alexander y Sadiku, 3.ª ed., sección 14.6): RLC en paralelo con dos bobinas en serie.

Entre los bornes, 20 µF y 25 kΩ en paralelo con la rama de 5 mH y 10 mH en serie: un RLC en paralelo con
L = 15 mH. ω0 = 1/√(LC), Q = ω0RC y B = 1/RC.
b) Para duplicar B hay que reducir la capacidad total a la mitad, 10 µF: un capacitor Cs en serie con el de
20 µF, con 1/Cs = 1/(10 µF) − 1/(20 µF).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 25e3, 5e-3 + 10e-3, 20e-6
    omega0 = 1 / math.sqrt(L * C)
    C_total = C / 2  # B = 1/RC se duplica
    return {
        'ω0 [rad/s]': omega0,
        'Q': omega0 * R * C,
        'B [rad/s]': 1 / (R * C),
        'b) C en serie [F]': 1 / (1 / C_total - 1 / C),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

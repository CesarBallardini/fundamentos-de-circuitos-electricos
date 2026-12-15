"""Problema 14.42 (Alexander y Sadiku, 3.ª ed., sección 14.6): ω0, Q y B de un RLC en serie y de uno en paralelo.

a) 2 Ω, 1 H, 0.4 F y 6 Ω en serie: RLC en serie con R = 8 Ω; ω0 = 1/√(LC), Q = ω0L/R y B = R/L.
b) 20 mH, 2 kΩ y la rama de 3 µF en serie con 6 µF, en paralelo: RLC en paralelo con C = 3·6/(3 + 6) = 2 µF;
ω0 = 1/√(LC), Q = ω0RC y B = 1/RC.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 2.0 + 6.0, 1.0, 0.4  # a) en serie
    omega0 = 1 / math.sqrt(L * C)
    resultado = {'a) ω0 [rad/s]': omega0, 'a) Q': omega0 * L / R, 'a) B [rad/s]': R / L}
    R, L, C = 2e3, 20e-3, 3e-6 * 6e-6 / (3e-6 + 6e-6)  # b) en paralelo
    omega0 = 1 / math.sqrt(L * C)
    resultado |= {'b) ω0 [rad/s]': omega0, 'b) Q': omega0 * R * C, 'b) B [rad/s]': 1 / (R * C)}
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

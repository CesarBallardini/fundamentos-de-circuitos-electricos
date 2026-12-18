"""Problema 9.85 (Alexander y Sadiku, 3.ª ed., sección 9.8): el puente de Wien.

R1 y R3 arriba; abajo, R2 + C2 en serie (frente a R3) y R4 ∥ C4 (frente a R1). El equilibrio
(R2 + 1/jωC2)(1/R4 + jωC4) = R1/R3 da dos condiciones: la parte imaginaria se anula con ω²R2R4C2C4 = 1 (la frecuencia)
y la real con R1/R3 = R2/R4 + C4/C2. Ejemplo: R1 = 2 kΩ, R2 = R3 = R4 = 1 kΩ, C2 = C4 = 1 µF, que cumplen la segunda.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, R2, R3, R4, C2, C4 = 2e3, 1e3, 1e3, 1e3, 1e-6, 1e-6
    cumple = math.isclose(R1 / R3, R2 / R4 + C4 / C2)  # condición de las partes reales con los valores del ejemplo
    return {
        'f': r'$\dfrac{1}{2\pi\sqrt{R_2R_4C_2C_4}}$',
        'condición de partes reales': r'$\dfrac{R_1}{R_3} = \dfrac{R_2}{R_4} + \dfrac{C_4}{C_2}$'
        if cumple
        else 'el ejemplo no cumple la condición',
        'ejemplo f [Hz]': 1 / (2 * math.pi * math.sqrt(R2 * R4 * C2 * C4)),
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

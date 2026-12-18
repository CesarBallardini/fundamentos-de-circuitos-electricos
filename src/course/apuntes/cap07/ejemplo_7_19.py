"""Ejemplo 7.19 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 294): circuito de retraso con una lámpara de neón.

Figura 7.73: 110 V cargan un capacitor de 0.1 µF a través de R1 = 1.5 MΩ y de R2, variable entre 0 y 2.5 MΩ; la
lámpara de neón en paralelo con el capacitor enciende a 70 V. τ = (R1 + R2)C va del valor con R2 = 0 al valor con
R2 máximo; con este, desde el capacitor descargado, 110(1 − e^(−t0/τ)) = 70 da t0 = τ·ln(110/40).

Respuesta del libro: a) τ entre 0.15 s y 0.4 s; b) t0 = 0.4046 s.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1, C = 1.5e6, 0.1e-6  # Ω, F
    tau_min = (R1 + 0.0) * C
    tau_max = (R1 + 2.5e6) * C
    t0 = tau_max * math.log(110.0 / (110.0 - 70.0))
    return {'τ mínimo [s]': tau_min, 'τ máximo [s]': tau_max, 't0 [s]': t0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

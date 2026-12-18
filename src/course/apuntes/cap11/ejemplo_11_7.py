"""Ejemplo 11.7 (Alexander y Sadiku, 3.ª ed., sección 11.4, p. 469): valor eficaz de una onda por tramos.

Figura 11.14: la corriente, de período T = 4 s, sube como i = 5t de 0 a 10 A en 0 < t < 2 s y vale −10 A en
2 < t < 4 s. Irms² = (1/T)∫i² dt = (1/4)[∫₀² 25t² dt + ∫₂⁴ 100 dt]; en un resistor de 2 Ω disipa Irms²·R.

Respuesta del libro: Irms = 8.165 A, P = 133.3 W.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    T = 4.0  # s
    integral_rampa = 25 * 2**3 / 3  # ∫ de 0 a 2 de (5t)² dt
    integral_constante = 100 * 2  # ∫ de 2 a 4 de (−10)² dt
    Irms = math.sqrt((integral_rampa + integral_constante) / T)
    return {'Irms [A]': Irms, 'P 2 Ω [W]': Irms**2 * 2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 7.13 (Alexander y Sadiku, 3.ª ed., sección 7.3): R, L y energía a partir de la respuesta natural.

RL en paralelo con v = 20e^(−1000t) V en el inductor e i = 4e^(−1000t) mA en el resistor. R = v/i, τ = 1 ms,
L = Rτ; la energía que disipa el resistor entre 0 y 0.5 ms es la integral de v·i = 80e^(−2000t) mW:
80 mW·(τ/2)(1 − e^(−2·0.5 ms/τ)).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 20.0 / 4e-3  # Ω
    tau = 1e-3  # s
    w = 20.0 * 4e-3 * tau / 2.0 * (1.0 - math.exp(-2.0 * 0.5e-3 / tau))
    return {'a) R [kΩ]': R / 1e3, 'a) L [H]': R * tau, 'a) τ [ms]': tau * 1e3, 'b) w [µJ]': w * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

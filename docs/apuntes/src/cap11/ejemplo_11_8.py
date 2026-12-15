"""Ejemplo 11.8 (Alexander y Sadiku, 3.ª ed., sección 11.4, p. 470): valor eficaz de una senoide en media onda.

Figura 11.16: v(t) = 10 sen t en 0 < t < π y 0 en π < t < 2π (período 2π). Vrms² = (1/2π)∫₀^π 100 sen²t dt
= (1/2π)·100·(π/2) = 25: la mitad de la energía de la senoide completa. En 10 Ω disipa Vrms²/R.

Respuesta del libro: Vrms = 5 V, P = 2.5 W.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    T = 2 * math.pi  # s
    integral = 100 * math.pi / 2  # ∫ de 0 a π de (10 sen t)² dt
    Vrms = math.sqrt(integral / T)
    return {'Vrms [V]': Vrms, 'P 10 Ω [W]': Vrms**2 / 10}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

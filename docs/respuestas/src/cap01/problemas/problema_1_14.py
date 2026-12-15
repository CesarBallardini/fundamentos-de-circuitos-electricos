"""Problema 1.14 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): carga hasta 1 s y potencia en 1 s.

Un dispositivo con v = 5 cos 2t V e i = 10(1 − e^−0.5t) A. La carga que pasó entre 0 y 1 s es
q = ∫₀¹ i dt = 10[t + 2e^−0.5t]₀¹, y la potencia en 1 s es p = v·i. La potencia absorbida es negativa: en ese
instante el dispositivo entrega potencia.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    q = 10 * ((1 + 2 * math.exp(-0.5)) - (0 + 2 * math.exp(0.0)))  # C, 10[t + 2e^−0.5t] entre 0 y 1
    t = 1.0  # s
    p = 5 * math.cos(2 * t) * 10 * (1 - math.exp(-0.5 * t))  # W
    return {'a) q [C]': q, 'b) p(1 s) [W]': p}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

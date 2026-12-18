"""Problema 7.20 (Alexander y Sadiku, 3.ª ed., sección 7.3): L, R y energía a partir de la respuesta natural.

RL en paralelo con v = 120e^(−50t) V e i = 30e^(−50t) A. R = v/i, τ = 1/50 s, L = Rτ; la energía inicial es
Li(0)²/2 y decae con e^(−2t/τ), así que la fracción disipada hasta t es 1 − e^(−2t/τ).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 120.0 / 30.0  # Ω
    tau = 1.0 / 50.0  # s
    L = R * tau
    return {
        'a) L [H]': L,
        'a) R [Ω]': R,
        'b) τ [ms]': tau * 1e3,
        'c) w(0) [J]': 0.5 * L * 30.0**2,
        'd) fracción en 10 ms': 1.0 - math.exp(-2.0 * 10e-3 / tau),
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

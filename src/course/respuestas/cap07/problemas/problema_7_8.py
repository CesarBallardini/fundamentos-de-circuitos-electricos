"""Problema 7.8 (Alexander y Sadiku, 3.ª ed., sección 7.2): R, C y energía a partir de la respuesta natural.

RC en paralelo con v = 10e^(−4t) V e i = 0.2e^(−4t) A en el resistor. R = v/i, τ = 1/4 s, C = τ/R; la energía
inicial es Cv(0)²/2 y decae como v², con e^(−2t/τ): la mitad se disipa en t = τ·ln 2/2.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 10.0 / 0.2  # Ω
    tau = 0.25  # s
    C = tau / R
    return {
        'a) R [Ω]': R,
        'a) C [mF]': C * 1e3,
        'b) τ [s]': tau,
        'c) w(0) [J]': 0.5 * C * 10.0**2,
        'd) t 50 % [ms]': tau * math.log(2.0) / 2.0 * 1e3,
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

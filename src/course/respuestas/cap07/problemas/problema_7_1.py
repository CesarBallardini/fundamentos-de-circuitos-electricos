"""Problema 7.1 (Alexander y Sadiku, 3.ª ed., sección 7.2): R y C a partir de la respuesta natural.

Un resistor y un capacitor en paralelo tienen v(t) = 56e^(−200t) V; la corriente que entra al resistor es
i(t) = 8e^(−200t) mA. R = v/i (el cociente de las amplitudes), τ = 1/200 s, C = τ/R, y la tensión cae a la mitad
cuando e^(−t/τ) = 1/2, en t = τ·ln 2.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 56.0 / 8e-3  # Ω
    tau = 1.0 / 200.0  # s
    C = tau / R
    return {
        'a) R [kΩ]': R / 1e3,
        'a) C [µF]': C * 1e6,
        'b) τ [ms]': tau * 1e3,
        'c) t mitad [ms]': tau * math.log(2.0) * 1e3,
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

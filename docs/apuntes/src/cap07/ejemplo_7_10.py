"""Ejemplo 7.10 (Alexander y Sadiku, 3.ª ed., sección 7.5, p. 277): capacitor que pasa de una fuente a otra.

Figura 7.43: en la posición A, el capacitor de 0.5 mF está sobre los 5 kΩ del divisor 3 kΩ–5 kΩ de 24 V; en t = 0
pasa a la posición B, que lo une por 4 kΩ a una fuente de 30 V. v(0) se obtiene del divisor, v(∞) = 30 V y
τ = 4 kΩ·0.5 mF; v(t) = v(∞) + [v(0) − v(∞)]e^(−t/τ).

Respuesta del libro: v(t) = 30 − 15e^(−0.5t) V; v(1) = 20.902 V y v(4) = 27.97 V.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 0.5e-3  # F
    v0 = 24.0 * 5e3 / (3e3 + 5e3)
    v_inf = 30.0
    tau = 4e3 * C

    def v(t):
        return v_inf + (v0 - v_inf) * math.exp(-t / tau)

    return {
        'v(0) [V]': v0,
        'v(∞) [V]': v_inf,
        'τ [s]': tau,
        'v(t) [V]': f'${v_inf:.4g} - {v_inf - v0:.4g}e^{{-{1 / tau:.4g}t}}$',
        'v(1) [V]': v(1.0),
        'v(4) [V]': v(4.0),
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

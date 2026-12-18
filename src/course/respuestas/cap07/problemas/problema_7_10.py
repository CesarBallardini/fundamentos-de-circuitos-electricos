"""Problema 7.10 (Alexander y Sadiku, 3.ª ed., sección 7.2): descarga de 20 µF hasta un tercio.

36 V, una llave y 9 kΩ llegan al paralelo de 3 kΩ y 20 µF; la llave se abre en t = 0. vo(0) es el divisor
3/(9 + 3) de 36 V; la descarga en 3 kΩ tiene τ = 3 kΩ·20 µF, y e^(−t/τ) = 1/3 da t = τ·ln 3.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo0 = 36.0 * 3e3 / (9e3 + 3e3)
    tau = 3e3 * 20e-6
    return {
        'τ [s]': tau,
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': 0.0,
        'vo(t) [V]': f'${vo0:.4g}e^{{-{1 / tau:.4g}t}}$',
        't a un tercio [ms]': tau * math.log(3.0) * 1e3,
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

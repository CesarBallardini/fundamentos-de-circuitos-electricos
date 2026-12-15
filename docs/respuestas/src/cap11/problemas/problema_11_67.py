"""Problema 11.67 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia de la fuente y de la carga de un inversor.

Inversor ideal con vs = 0.6 sen(2t + 20°) V: 8 Ω y 3 H en serie a la entrada −, 10 Ω en paralelo con 0.1 F
de realimentación, y 12 Ω a la salida. Vs = (0.6/√2)∠−70° V rms; la entrada − es tierra virtual:
I = Vs/(8 + j6), Vo = −I·(10 ∥ −j5). S = Vs I* y P = |Vo|²/12.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 2.0  # rad/s
    Vs = cmath.rect(0.6 / math.sqrt(2), math.radians(20 - 90))  # sen(x) = cos(x − 90°); V rms
    Zi = 8 + 1j * omega * 3
    Zc = 1 / (1j * omega * 0.1)
    Zf = 10 * Zc / (10 + Zc)
    I_entrada = Vs / Zi
    Vo = -I_entrada * Zf
    return {'a) S fuente [VA]': Vs * I_entrada.conjugate(), 'b) P 12 Ω [W]': abs(Vo) ** 2 / 12}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

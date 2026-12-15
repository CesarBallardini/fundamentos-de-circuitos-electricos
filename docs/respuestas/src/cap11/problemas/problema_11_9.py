"""Problema 11.9 (Alexander y Sadiku, 3.ª ed., sección 11.2): amplificador no inversor con carga RC.

Vs = 10∠30° V rms en la entrada + de un amplificador operacional ideal; de la salida a la entrada − va
10 + j6 kΩ, y de la entrada − a tierra 2 + j4 kΩ. La carga es 20 kΩ en serie con −j12 kΩ.
Vo = Vs[1 + (10 + j6)/(2 + j4)]; I = Vo/(20 − j12) kΩ; con fasores eficaces, P = |I|²·20 kΩ.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(10, math.radians(30))  # V rms
    Zf, Zg = (10 + 6j) * 1e3, (2 + 4j) * 1e3  # Ω
    Vo = Vs * (1 + Zf / Zg)
    I_carga = Vo / ((20 - 12j) * 1e3)
    return {'Vo rms [V]': Vo, 'P 20 kΩ [W]': abs(I_carga) ** 2 * 20e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

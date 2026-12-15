"""Problema 6.84 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia y energía de un inductor.

Inductor de 8 mH con i = 5 sen²(πt) mA. v = L di/dt = 8 mH·5π sen(2πt) mA/s, p = v·i =
0.2π sen(2πt) sen²(πt) µW y w = Li²/2. En t = 0.5 s la corriente es máxima y di/dt = 0, así que p = 0; el
residuo de redondeo se redondea para que no cambie de signo entre plataformas.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 8e-3  # H
    k = L * 5e-3 * math.pi * 5e-3 * 1e6 / math.pi  # µW, coeficiente de π sen(2πt) sen²(πt)
    t = 0.5  # s
    i = 5e-3 * math.sin(math.pi * t) ** 2  # A
    v = L * 5e-3 * math.pi * math.sin(2 * math.pi * t)  # V
    return {
        'p(t) [µW]': f'${k:g}\\pi\\sin(2\\pi t)\\sin^2(\\pi t)$',
        'p(0.5 s) [W]': round(v * i, 15) + 0.0,
        'w(0.5 s) [nJ]': 0.5 * L * i**2 * 1e9,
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

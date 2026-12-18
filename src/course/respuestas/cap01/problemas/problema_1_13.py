"""Problema 1.13 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): potencia y energía con carga y tensión senoidales.

Por el terminal + entra la carga q = 10 sen 4πt mC y la tensión es v = 10 sen 4πt V. La corriente es
i = dq/dt = 40π cos 4πt mA y la potencia p = v·i = 0.2π sen 8πt W, que se evalúa en 0.3 s. La energía entre 0 y
0.6 s es W = ∫₀^0.6 p dt = 0.2π/(8π)·(1 − cos(8π·0.6)).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    t = 0.3  # s
    v = 10 * math.sin(4 * math.pi * t)  # V
    i = 40e-3 * math.pi * math.cos(4 * math.pi * t)  # A, dq/dt
    W = 0.2 * math.pi / (8 * math.pi) * (1 - math.cos(8 * math.pi * 0.6))  # J, ∫₀^0.6 0.2π sen 8πt dt
    return {'a) p(0.3 s) [W]': v * i, 'b) W [mJ]': W * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

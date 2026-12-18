"""Problema 6.38 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión de un inductor por tramos.

Inductor de 40 mH sin corriente para t < 0 y con i = t·e^(−2t) A después. v = L di/dt: 0 para t < 0 y, con la
regla del producto, 40(1 − 2t)e^(−2t) mV para t > 0.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 40e-3  # H
    a = L * 1e3  # mV, coeficiente de (1 − 2t)e^(−2t)
    return {'v(t) [mV]': f'0 para t < 0; ${a:g}(1-2t)e^{{-2t}}$ para t > 0'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

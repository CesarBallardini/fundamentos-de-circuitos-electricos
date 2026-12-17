"""Problema 1.16 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): potencia y energía por tramos.

Figura 1.27: la corriente sube linealmente de 0 a 60 mA en 2 s y baja a 0 en 4 s; la tensión es 5 V hasta 2 s y
−5 V de 2 a 4 s. Por tramos, p = v·i es 150t mW y 150t − 600 mW: dos rectas, así que la energía, el área bajo
p(t), resulta exacta por trapecios. La potencia salta de 300 mW a −300 mW en 2 s y las dos áreas se cancelan.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # p(t) en mW en los extremos de cada tramo: i = 30t mA con v = 5 V; i = 120 − 30t mA con v = −5 V.
    W_02 = float(np.trapezoid([5 * 0.0, 5 * 60.0], [0.0, 2.0]))  # mJ
    W_24 = float(np.trapezoid([-5 * 60.0, -5 * 0.0], [2.0, 4.0]))  # mJ
    return {
        'a) p(t)': '$150t$ mW en 0–2 s, $150t-600$ mW en 2–4 s, 0 después',
        'W de 0 a 2 s [mJ]': W_02,
        'W de 2 a 4 s [mJ]': W_24,
        'b) W [mJ]': W_02 + W_24,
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

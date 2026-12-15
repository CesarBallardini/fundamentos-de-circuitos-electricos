"""Problema 6.61 (Alexander y Sadiku, 3.ª ed., sección 6.5): divisor inductivo de corriente.

Figura 6.83: is = 3e^(−t) mA sobre 20 mH (i1, vo) en paralelo con 4 mH + 6 mH (i2). Leq = 20 ∥ 10 mH. Si las
corrientes iniciales se reparten como is(0) (1 mA y 2 mA), el divisor de corriente vale siempre: i1 = is·10/30 e
i2 = is·20/30. vo = Leq dis/dt y la energía del de 20 mH en t = 1 s es Li1²/2.
"""

import math
import sys


def paralelo(*inductancias):
    """Inductancia equivalente de inductores en paralelo."""
    return 1.0 / sum(1.0 / x for x in inductancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Leq = paralelo(20e-3, 4e-3 + 6e-3)  # H
    k1, k2 = 10 / 30, 20 / 30  # fracciones de is
    vo = Leq * -3e-3 * 1e6  # µV, coeficiente de e^(−t) en Leq·dis/dt
    i1 = k1 * 3e-3 * math.exp(-1.0)  # A en t = 1 s
    return {
        'a) Leq [mH]': Leq * 1e3,
        'a) i1(t) [mA]': '$e^{-t}$',  # k1·3 = 1 mA
        'a) i2(t) [mA]': f'${3 * k2:g}e^{{-t}}$',
        'b) vo(t) [µV]': f'${vo:g}e^{{-t}}$',
        'c) w 20 mH (1 s) [nJ]': 0.5 * 20e-3 * i1**2 * 1e9,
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

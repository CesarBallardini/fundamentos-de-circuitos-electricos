"""Problema 18.67 (Alexander y Sadiku, 3.ª ed., sección 18.7): razón de Nyquist de una senc.

g(t) = senc(200πt) = sen(200πt)/(200πt).

Planteo: senc(Wt) ⇔ (π/W)·[rectángulo |ω| < W]: con W = 200π rad/s la señal llega hasta 100 Hz; fs = 2·100 Hz y Ts
= 1/fs. Nota: Con la convención del libro, senc x = (sen x)/x.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = 200 * math.pi  # rad/s: senc(Wt) ocupa |ω| < W
    f_max = W / (2 * math.pi)  # Hz
    fs = 2 * f_max
    return {'tasa de Nyquist [Hz]': fs, 'período de Nyquist [s]': 1 / fs}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

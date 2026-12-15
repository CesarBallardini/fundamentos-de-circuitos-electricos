"""Problema 5.83 (Alexander y Sadiku, 3.ª ed., sección 5.10): diseño de un CDA de seis bits.

Un sumador inversor con Rf = 10 kΩ y entradas Rk = 10 kΩ·2^(k−1) (10, 20, 40, 80, 160 y 320 kΩ), con bits de
0 o 1 V, da −Vo = V1 + V2/2 + V3/4 + V4/8 + V5/16 + V6/32. a) Se busca, entre las 64 palabras, la que da
−Vo = 1.1875 V; b) −Vo para 011011; c) el máximo, con 111111. Es un diseño posible: con otra escala (otro Rf o
bits de otra tensión) cambian las palabras y los valores.
"""

import math
import sys

Rf = 10e3
R = [10e3 * 2**k for k in range(6)]  # R1 (bit más significativo) a R6


def cda(bits):
    """−Vo [V] para la palabra bits = 'V1…V6' (cada bit de 0 o 1 V): −Vo = Σ (Rf/Rk)·Vk."""
    return sum(Rf / r * int(b) for r, b in zip(R, bits, strict=True))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    palabra = next(f'{N:06b}' for N in range(64) if math.isclose(cda(f'{N:06b}'), 1.1875))
    return {
        'diseño': 'sumador inversor con Rf = 10 kΩ y entradas de 10, 20, 40, 80, 160 y 320 kΩ; bits de 0 o 1 V',
        'a) palabra V1…V6': palabra,
        'b) −Vo [V]': cda('011011'),
        'c) −Vo máx [V]': cda('111111'),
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

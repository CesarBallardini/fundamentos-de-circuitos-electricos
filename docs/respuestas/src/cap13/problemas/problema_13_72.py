"""Problema 13.72 (Alexander y Sadiku, 3.ª ed., sección 13.7): banco Δ-Y de tres transformadores.

Tres transformadores de 12 470/7200 V (eficaces) en Δ-Y alimentados con 12 470 V de línea; 60 MVA. Cada
unidad lleva 20 MVA: I = 20 MVA/V del devanado; en la delta, IL = √3·Ifase; en la estrella, IL = Ifase.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vp, Vs, S = 12470.0, 7200.0, 60e6
    Ip, Is = S / 3 / Vp, S / 3 / Vs  # corrientes de los devanados
    return {
        'n': Vs / Vp,
        'I devanado primario [A]': Ip,
        'I devanado secundario [A]': Is,
        'I línea entrada [A]': math.sqrt(3) * Ip,
        'I línea salida [A]': Is,
        'V línea salida [V]': math.sqrt(3) * Vs,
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

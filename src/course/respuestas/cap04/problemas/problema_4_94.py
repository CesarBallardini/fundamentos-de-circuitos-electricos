"""Problema 4.94 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): atenuador en L.

Atenuador en L (Rs en serie, Rp en derivación) entre un generador de 12 V con Rg = 100 Ω y la carga. Sin carga,
Vo/Vg = Rp/(Rg + Rs + Rp) = 0.125, y la resistencia vista desde la salida Rp ∥ (Rg + Rs) = 100 Ω. De la primera,
Rg + Rs = 7Rp; en la segunda, 7Rp/8 = 100 Ω. En b), el Thevenin de la salida (0.125·12 V con 100 Ω) con 50 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    rp = 100.0 * 8.0 / 7.0  # 7Rp/8 = 100 Ω
    rs = 7.0 * rp - 100.0  # Rg + Rs = 7Rp
    vth = 0.125 * 12.0  # tensión de salida sin carga
    return {
        'a) Rs [Ω]': rs,
        'a) Rp [Ω]': rp,
        'b) i con 50 Ω [mA]': vth / (100.0 + 50.0) * 1e3,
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

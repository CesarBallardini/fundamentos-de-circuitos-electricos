"""Problema 19.15 (Alexander y Sadiku, 3.ª ed., sección 19.2): máxima transferencia de potencia desde una red z.

Figura 19.76: [z] = [40, 60; 80, 120] Ω, fuente de 120 V eficaces con 10 Ω. Con las fórmulas de 19.14, ZTh = z22 −
z12·z21/(z11 + Zs) y VTh = z21·Vs/(z11 + Zs); la carga óptima es ZL = ZTh* y Pmax = |VTh|²/(4·RTh), sin el factor ½
porque la tensión es eficaz.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z11, z12, z21, z22 = 40.0, 60.0, 80.0, 120.0
    Vs, Zs = 120.0, 10.0
    ZTh = z22 - z12 * z21 / (z11 + Zs)
    VTh = z21 * Vs / (z11 + Zs)
    return {
        'ZL [Ω]': ZTh.conjugate(),
        'Pmax [W]': abs(VTh) ** 2 / (4 * ZTh.real),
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

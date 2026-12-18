"""Problema 6.32 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitores con tensiones iniciales.

Figura 6.64: is = 30e^(−2t) mA pasa por 12 µF (v1(0) = 50 V) y luego por 20 µF ∥ 40 µF (v2(0) = 20 V). Cada
capacitor integra la corriente que lo recorre: ∫₀ᵗ 30e^(−2τ) mA dτ = 15(1 − e^(−2t)) mC, dividida por 12 µF para
v1 y por 60 µF para v2. Las energías, Cv²/2 en t = 0.5 s.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    carga = 15e-3  # C, ∫₀^∞ is dτ
    a1, a2 = carga / 12e-6, carga / 60e-6  # V, coeficientes de (1 − e^(−2t))
    v1 = 50 + a1 * (1 - math.exp(-1.0))  # V en t = 0.5 s
    v2 = 20 + a2 * (1 - math.exp(-1.0))
    return {
        'a) v1(t) [V]': f'${50 + a1:g}-{a1:g}e^{{-2t}}$',
        'a) v2(t) [V]': f'${20 + a2:g}-{a2:g}e^{{-2t}}$',
        'b) w 12 µF [J]': 0.5 * 12e-6 * v1**2,
        'b) w 20 µF [J]': 0.5 * 20e-6 * v2**2,
        'b) w 40 µF [J]': 0.5 * 40e-6 * v2**2,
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

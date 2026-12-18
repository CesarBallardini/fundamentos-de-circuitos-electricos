"""Problema 6.62 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductores en serie y en paralelo.

Figura 6.84: v = 12e^(−3t) mV aplicada a 25 mH en serie con 20 mH (i1) ∥ 60 mH (i2); i1(0) = −10 mA. El paralelo
vale 15 mH y recibe 15/40 de v. Los datos no fijan i2(0): se supone que la corriente total no tiene parte
constante, i = (1/40 mH)∫v dτ = −100e^(−3t) mA, así que i(0) = −100 mA. Cada rama: i_k(0) + (1/L_k)∫₀ᵗ vp dτ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vp = 15 / 40 * 12e-3  # V, coeficiente de e^(−3t) en la tensión del paralelo
    i0 = -12e-3 / 3 / 40e-3 * 1e3  # mA, i(0) de la corriente total sin parte constante
    i1_0 = -10.0  # mA
    i2_0 = i0 - i1_0
    a1, a2 = vp / 3 / 20e-3 * 1e3, vp / 3 / 60e-3 * 1e3  # mA, coeficientes de (1 − e^(−3t))
    return {
        'a) i2(0) [mA]': i2_0,
        'b) i1(t) [mA]': f'${i1_0 + a1:g}-{a1:g}e^{{-3t}}$',
        'b) i2(t) [mA]': f'${i2_0 + a2:g}-{a2:g}e^{{-3t}}$',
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

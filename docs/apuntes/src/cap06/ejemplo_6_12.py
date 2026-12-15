"""Ejemplo 6.12 (Alexander y Sadiku, 3.ª ed., sección 6.5, p. 233): inductores con corrientes iniciales.

Figura 6.33: la corriente i(t) = 4(2 − e^(−10t)) mA entra por un inductor de 2 H (v1) y se divide entre 4 H (i1) y
12 H (i2) en paralelo (v2), con i2(0) = −1 mA. Por la LCK, i1(0) = i(0) − i2(0). El paralelo vale 3 H y el total
5 H; con di/dt = 40e^(−10t) mA/s, cada tensión es L di/dt. Cada corriente de rama es su valor inicial más
(1/L)∫₀ᵗ v2 dτ, con ∫₀ᵗ 120e^(−10τ) dτ = 12(1 − e^(−10t)). Se evalúan también i1 y v en t = 0.1 s.

Respuesta del libro: i1(0) = 5 mA; v = 200e^(−10t) mV, v1 = 80e^(−10t) mV, v2 = 120e^(−10t) mV; i1 = 8 − 3e^(−10t)
mA e i2 = −e^(−10t) mA.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i0 = 4.0 * (2 - 1)  # mA, i(0)
    i1_0 = i0 - (-1.0)  # mA, LCK en t = 0
    Lp = 4.0 * 12.0 / (4.0 + 12.0)  # H, el paralelo
    di = 4.0 * 10  # mA/s, coeficiente de di/dt = 40e^(−10t)
    v, v1, v2 = (2.0 + Lp) * di, 2.0 * di, Lp * di  # mV, coeficientes de e^(−10t)
    # i1 = i1(0) + (v2/10)(1 − e^(−10t))/4; i2 = −1 + (v2/10)(1 − e^(−10t))/12 = −e^(−10t).
    i1_inf, i1_coef = i1_0 + v2 / 10 / 4.0, v2 / 10 / 4.0
    return {
        'i1(0) [mA]': i1_0,
        'v(t) [mV]': f'${v:g}e^{{-10t}}$',
        'v1(t) [mV]': f'${v1:g}e^{{-10t}}$',
        'v2(t) [mV]': f'${v2:g}e^{{-10t}}$',
        'i1(t) [mA]': f'${i1_inf:g}-{i1_coef:g}e^{{-10t}}$',
        'i2(t) [mA]': '$-e^{-10t}$',
        'i1(0.1 s) [mA]': i1_inf - i1_coef * math.exp(-1.0),
        'v(0.1 s) [mV]': v * math.exp(-1.0),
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

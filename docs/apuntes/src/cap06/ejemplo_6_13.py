"""Ejemplo 6.13 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 235): un integrador sumador.

Figura 6.36: v1 = 10 cos 2t mV entra por 3 MΩ y v2 = 0.5t mV por 100 kΩ a la entrada inversora; el capacitor de
2 µF, descargado, va de esa entrada a la salida. vo = −(1/R1C)∫₀ᵗ v1 dτ − (1/R2C)∫₀ᵗ v2 dτ, con 1/(R1C) = 1/6 s⁻¹
y 1/(R2C) = 5 s⁻¹: vo = −(10/(2·6)) sen 2t − 5(0.5/2)t² mV. Se evalúa vo en t = 1 s.

Respuesta del libro: vo = −0.833 sen 2t − 1.25t² mV.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1, R2, C = 3e6, 100e3, 2e-6  # Ω, Ω, F
    a = (1 / (R1 * C)) * 10 / 2  # mV, coeficiente de sen 2t (∫ cos 2τ dτ = sen 2t / 2)
    b = (1 / (R2 * C)) * 0.5 / 2  # mV/s², coeficiente de t² (∫ τ dτ = t²/2)
    return {
        'vo(t) [mV]': f'$-{a:.3g}\\sin 2t-{b:.3g}t^2$',
        'vo(1 s) [mV]': -a * math.sin(2.0) - b * 1.0**2,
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

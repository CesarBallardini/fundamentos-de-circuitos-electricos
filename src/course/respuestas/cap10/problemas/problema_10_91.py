"""Problema 10.91 (Alexander y Sadiku, 3.ª ed., sección 10.9): oscilador con una red RLC serie.

Figura 10.133: un no inversor de ganancia 1 + 80k/20k = 5 se realimenta con 0.4 mH, 2 nF y R en serie sobre 10 kΩ.

β = 10k/(10k + R + jωL + 1/jωC) es real en ω0 = 1/√(LC), y la oscilación se sostiene si 5β = 1, es decir
R = 10 kΩ·(5 − 1) = 40 kΩ (el valor límite: con R menor la oscilación crece).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L, C = 0.4e-3, 2e-9
    f0_kHz = 1 / (2 * math.pi * math.sqrt(L * C)) / 1e3
    ganancia = 1 + 80 / 20
    R_k = 10 * (ganancia - 1)  # 5·10/(10 + R) = 1
    return {
        'a) f0 [kHz]': f0_kHz,
        'b) R [kΩ]': R_k,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 10.89 (Alexander y Sadiku, 3.ª ed., sección 10.9): simulador de inductancia.

Figura 10.131: dos amplificadores operacionales y la cadena R1, R2, R3, C y R4 desde tierra hasta la entrada; las
dos entradas + están en la entrada, de modo que las dos entradas − copian Ven.

Nodo entre R1 y R2: Ven/R1 = (V2 − Ven)/R2, así que V2 = Ven(1 + R2/R1); nodo entre R3 y C:
(V2 − Ven)/R3 = jωC(Ven − V4); y la corriente de entrada, Ien = (Ven − V4)/R4 = Ven·R2/(jωCR1R3R4): la entrada
es una inductancia Leq = CR1R3R4/R2. El ejemplo numérico usa R1 = R2 = R3 = R4 = 1 kΩ, C = 1 µF y ω = 1000
rad/s (Leq = 1 H, Zen = j1000 Ω).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1 = R2 = R3 = R4 = 1e3
    C, w = 1e-6, 1e3
    Ven = 1.0
    V2 = Ven * (1 + R2 / R1)
    V4 = Ven - (V2 - Ven) / (R3 * 1j * w * C)
    Ien = (Ven - V4) / R4
    return {
        'Leq': r'$\dfrac{R_1R_3R_4}{R_2}C$',
        'ejemplo Zen [Ω]': Ven / Ien,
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

"""Problema de práctica 11.16 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 486): la lectura de un wattímetro.

Figura 11.33 (valores eficaces): la fuente de 120∠30° V rms alimenta, a través de la bobina de corriente del
wattímetro, un resistor de 4 Ω y un capacitor de −j2 Ω en serie, y detrás un inductor de j9 Ω en paralelo con un
resistor de 12 Ω. La bobina de tensión está conectada entre la salida de la bobina de corriente y el conductor
inferior: mide la tensión de la fuente, y el wattímetro indica la potencia promedio que la fuente entrega,
Re(V I*). Comprobación: la suma de las potencias de los dos resistores.

Respuesta del libro: 1437 W.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = cmath.rect(120, math.radians(30))  # V rms
    Zp = 1 / (1 / 9j + 1 / 12)  # j9 Ω ∥ 12 Ω
    Z = 4 - 2j + Zp
    Ifuente = V / Z
    Vp = Ifuente * Zp
    return {
        'Z [Ω]': Z,
        'I [A]': Ifuente,
        'P wattímetro [W]': (V * Ifuente.conjugate()).real,
        'P de los resistores [W]': abs(Ifuente) ** 2 * 4 + abs(Vp) ** 2 / 12,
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

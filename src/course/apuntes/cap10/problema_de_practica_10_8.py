"""Problema de práctica 10.8 (Alexander y Sadiku, 3.ª ed., sección 10.6, p. 428): equivalente de Thevenin.

Figura 10.24 (dada con impedancias): fuente de 30∠20° V (+ arriba), 6 Ω y j2 Ω en serie hasta el terminal a; −j4 Ω
de a a la línea inferior; el terminal b se une a la línea inferior por un resistor de 10 Ω.

Planteo: con la fuente en corto, entre a y b se ven (6 + j2) ∥ (−j4) y los 10 Ω en serie. A circuito abierto no
circula corriente por los 10 Ω, b queda a la tensión de la línea inferior y Vth es la del capacitor (un divisor).
Comprobación: la corriente de un cortocircuito entre a y b, calculada en el circuito original, es Vth/Zth.

Respuesta del libro: Zth = 12.4 − j3.2 Ω, Vth = 18.97∠−51.57° V.
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs = cmath.rect(30, math.radians(20))
    Zth = par(6 + 2j, -4j) + 10
    Vth = Vs * (-4j) / (6 + 2j - 4j)
    # Cortocircuito entre a y b: los 10 Ω quedan en paralelo con −j4 Ω; la fuente ve 6 + j2 + (−j4 ∥ 10).
    Zp = par(-4j, 10)
    Isc = Vs / (6 + 2j + Zp) * Zp / 10
    return {'Zth [Ω]': Zth, 'Vth [V]': Vth, 'Isc [A]': Isc, 'Vth/Isc [Ω]': Vth / Isc}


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

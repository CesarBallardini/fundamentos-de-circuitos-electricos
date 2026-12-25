"""Problema de práctica 11.6 (Alexander y Sadiku, 3.ª ed., sección 11.3, p. 467): carga resistiva de máxima potencia.

Figura 11.12 (fasores de pico): fuente de 120∠60° V (+ arriba), resistor de 80 Ω e inductor de j60 Ω en serie hasta
el nodo c, del que bajan en paralelo un resistor de 90 Ω, un capacitor de −j30 Ω y la carga RL.

Planteo: equivalente de Thevenin en los terminales de RL, ZTh = (80 + j60) ∥ 90 ∥ (−j30) y VTh por divisor de
tensión; como la carga sólo es resistiva, RL = |ZTh| (11.21) y P = ½|I|²RL. Comprobación: la expresión cerrada
|VTh|²/[4(|ZTh| + RTh)] y la potencia con RL ± 10 %, menor.

Respuesta del libro: RL = 30 Ω, P = 6.863 W.
"""

import cmath
import math
import sys


def par(*z):
    """La impedancia de varias en paralelo."""
    return 1 / sum(1 / x for x in z)


def potencia(vth, zth, rl):
    """La potencia promedio del resistor rl alimentado por el equivalente de Thevenin (fasores de pico)."""
    return 0.5 * abs(vth / (zth + rl)) ** 2 * rl


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs = cmath.rect(120, math.radians(60))  # V, pico
    Zs, R, ZC = 80 + 60j, 90.0, -30j  # Ω
    Zth = par(Zs, R, ZC)
    Vth = Vs * par(R, ZC) / (Zs + par(R, ZC))
    RL = abs(Zth)
    return {
        'Zth [Ω]': Zth,
        'Vth [V]': Vth,
        'RL [Ω]': RL,
        'P [W]': potencia(Vth, Zth, RL),
        'P con la expresión cerrada [W]': abs(Vth) ** 2 / (4 * (abs(Zth) + Zth.real)),
        'P con 0.9 RL [W]': potencia(Vth, Zth, 0.9 * RL),
        'P con 1.1 RL [W]': potencia(Vth, Zth, 1.1 * RL),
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

"""Problema de práctica 10.6 (Alexander y Sadiku, 3.ª ed., sección 10.4, p. 424): dos frecuencias.

Figura 10.15: fuente de 30 sen 5t V (+ arriba) y 8 Ω en serie hasta el nodo superior; de ese nodo a tierra, el
capacitor de 0.2 F (con vo, + arriba), la bobina de 1 H y la fuente de 2 cos 10t A (flecha hacia arriba).

Planteo: superposición con un circuito fasorial por frecuencia. A 5 rad/s (fuente de corriente abierta): fasor
30∠−90° V, capacitor −j1 Ω, bobina j5 Ω. A 10 rad/s (fuente de tensión en corto): 2∠0° A, −j0.5 Ω, j10 Ω. Cada
fasor vuelve al tiempo con su frecuencia; la fase del primer término en seno es la del fasor más 90°.

Respuesta del libro: vo = 4.631 sen(5t − 81.12°) + 1.051 cos(10t − 86.24°) V.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w1, w2 = 5.0, 10.0
    # A 5 rad/s: la fuente de tensión con sus 8 Ω vista como fuente de corriente (−j30/8) sobre tres admitancias.
    V5 = (-30j / 8) / (1 / 8 + 1j * w1 * 0.2 + 1 / (1j * w1 * 1))
    # A 10 rad/s: la fuente de 2 A sobre 8 Ω, el capacitor y la bobina en paralelo.
    V10 = 2 / (1 / 8 + 1j * w2 * 0.2 + 1 / (1j * w2 * 1))
    return {
        'Vo a 5 rad/s [V]': V5,
        'Vo a 10 rad/s [V]': V10,
        'fase en seno del término de 5 rad/s [°]': math.degrees(cmath.phase(V5)) + 90,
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

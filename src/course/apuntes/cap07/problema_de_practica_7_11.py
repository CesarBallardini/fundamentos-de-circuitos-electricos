"""Problema de práctica 7.11 (Alexander y Sadiku, 3.ª ed., sección 7.5, p. 279): una fuente sale y otra entra.

Figura 7.47: la fuente 20u(−t) V (+ arriba) y un resistor de 5 Ω (i hacia la derecha) llegan al nodo a, con el
capacitor de 0.2 F (v); un interruptor que se cierra en t = 0 une a con el nodo b, donde hay un resistor de 10 Ω a
tierra y una fuente de 3 A que inyecta hacia arriba.

Planteo: para t < 0 la fuente vale 20 V y el capacitor abierto deja i = 0 y v = 20 V; para t > 0 la fuente vale cero
(un cortocircuito) y el capacitor ve la fuente de 3 A con 5 ∥ 10 Ω.

Respuesta del libro: i = 0 y v = 20 V para t < 0; i = −2(1 + e^(−1.5t)) A y v = 10(1 + e^(−1.5t)) V para t > 0.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C, v0 = 0.2, 20.0
    R_Th = par(5.0, 10.0)
    v_inf = 3.0 * R_Th
    tau = R_Th * C

    def v(t):
        return v_inf + (v0 - v_inf) * math.exp(-t / tau)

    return {
        'v(0−) [V]': v0,
        'i(0−) [A]': 0.0,
        'v(∞) [V]': v_inf,
        'τ [s]': tau,
        'i(0+) [A]': -v(0.0) / 5.0,  # la fuente apagada pone a tierra el extremo izquierdo del resistor
        'v(1 s) [V]': v(1.0),
        'i(1 s) [A]': -v(1.0) / 5.0,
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

"""Problema de práctica 7.18 (Alexander y Sadiku, 3.ª ed., sección 7.8, p. 293): RL con corriente inicial.

Figura 7.71: la fuente de 12 A (hacia arriba) con 30 Ω en paralelo llega por un interruptor, que se cierra en t = 0,
al nodo del resistor de 6 Ω; de ese nodo, un resistor de 5 Ω lleva al inductor de 2 H (i hacia abajo); i(0) = 10 A.

Planteo: equivalente de Thevenin de la fuente con 30 ∥ 6 Ω: V_Th = 12 · (30 ∥ 6) V detrás de 30 ∥ 6 Ω; el inductor ve
esa resistencia más 5 Ω.

Respuesta del libro: i = 6 + 4e^(−5t) A.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L, i0 = 2.0, 10.0
    R_p = par(30.0, 6.0)
    V_Th = 12.0 * R_p
    R_Th = R_p + 5.0
    i_inf = V_Th / R_Th
    tau = L / R_Th
    return {
        'i(∞) [A]': i_inf,
        'R_Th [Ω]': R_Th,
        'τ [s]': tau,
        'i(0.2 s) [A]': i_inf + (i0 - i_inf) * math.exp(-0.2 / tau),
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

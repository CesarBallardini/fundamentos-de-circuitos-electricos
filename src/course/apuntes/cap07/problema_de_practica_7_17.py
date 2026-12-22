"""Problema de práctica 7.17 (Alexander y Sadiku, 3.ª ed., sección 7.8, p. 290): respuesta escalón de un RC.

Figura 7.66: la fuente de 12 V y un resistor de 3 Ω llegan por un interruptor, que se cierra en t = 0, al nodo del
resistor de 6 Ω y del capacitor de 0.5 F, con la tensión v(t); el capacitor parte descargado.

Planteo: equivalente de Thevenin visto desde el capacitor: V_Th = 12 · 6/9 V, R_Th = 3 ∥ 6 Ω, τ = R_Th C.

Respuesta del libro: v = 8(1 − e^(−t)) V, t > 0.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 0.5
    V_Th = 12.0 * 6.0 / (3.0 + 6.0)
    R_Th = par(3.0, 6.0)
    tau = R_Th * C
    return {'v(∞) [V]': V_Th, 'R_Th [Ω]': R_Th, 'τ [s]': tau, 'v(1 s) [V]': V_Th * (1.0 - math.exp(-1.0 / tau))}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

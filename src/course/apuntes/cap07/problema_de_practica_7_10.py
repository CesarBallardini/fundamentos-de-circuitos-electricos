"""Problema de práctica 7.10 (Alexander y Sadiku, 3.ª ed., sección 7.5, p. 278): se conecta una segunda fuente.

Figura 7.44: la fuente de 10 V (+ arriba) y un resistor de 2 Ω llegan al nodo a, con el capacitor de 1/3 F (v); un
interruptor que se cierra en t = 0 une a, por un resistor de 6 Ω, con una fuente de 5 V que tiene el menos arriba
(su terminal superior está a −5 V).

Planteo: v(0) = 10 V; para t > 0, v(∞) sale de la LCK en a con el capacitor abierto, y R_Th = 2 ∥ 6 Ω.

Respuesta del libro: v = −5 + 15e^(−2t) V, v(0.5) = 0.5182 V. Errata: v(∞) = (10 · 6 − 5 · 2)/8 = 6.25 V, de modo
que v = 6.25 + 3.75e^(−2t) V y v(0.5) = 7.630 V.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C, v0 = 1.0 / 3.0, 10.0
    v_inf = (10.0 / 2.0 + (-5.0) / 6.0) / (1.0 / 2.0 + 1.0 / 6.0)  # LCK en a con el capacitor abierto
    tau = par(2.0, 6.0) * C
    return {
        'v(0) [V]': v0,
        'v(∞) [V]': v_inf,
        'τ [s]': tau,
        'v(0.5 s) [V]': v_inf + (v0 - v_inf) * math.exp(-0.5 / tau),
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

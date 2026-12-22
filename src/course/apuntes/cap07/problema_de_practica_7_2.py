"""Problema de práctica 7.2 (Alexander y Sadiku, 3.ª ed., sección 7.2, p. 259): carga previa y descarga.

Figura 7.10: fuente de 24 V, resistor de 6 Ω e interruptor que se abre en t = 0 hacia el nodo del capacitor de 1/6 F
(v), con resistores de 12 Ω y 4 Ω en paralelo con él.

Planteo: para t < 0 el capacitor es un circuito abierto y v(0) sale del divisor entre 6 Ω y 12 ∥ 4 = 3 Ω; para t > 0
el capacitor se descarga sobre los 3 Ω, τ = 3 · 1/6 s.

Respuesta del libro: v = 8e^(−2t) V, wC(0) = 5.33 J.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 1.0 / 6.0
    R_p = par(12.0, 4.0)
    v0 = 24.0 * R_p / (6.0 + R_p)
    tau = R_p * C
    return {
        'v(0) [V]': v0,
        'τ [s]': tau,
        'wC(0) [J]': 0.5 * C * v0**2,
        'v(1 s) [V]': v0 * math.exp(-1.0 / tau),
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

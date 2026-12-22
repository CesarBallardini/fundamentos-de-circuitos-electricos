"""Problema de práctica 7.1 (Alexander y Sadiku, 3.ª ed., sección 7.2, p. 258): descarga en una red de resistores.

Figura 7.7: resistores de 12 Ω y 6 Ω en paralelo entre el nodo x y tierra (vx); un resistor de 8 Ω, con io hacia la
derecha, lleva del nodo x al capacitor de 1/3 F, con vC(0) = 30 V.

Planteo: R_eq = 8 + 12 ∥ 6 vista desde el capacitor, τ = R_eq C; vx sale del divisor entre 12 ∥ 6 y 8 Ω, e
io = (vx − vC)/8.

Respuesta del libro: vC = 30e^(−0.25t) V, vx = 10e^(−0.25t) V, io = −2.5e^(−0.25t) A.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C, v0 = 1.0 / 3.0, 30.0
    R_eq = 8.0 + par(12.0, 6.0)
    tau = R_eq * C
    vx0 = par(12.0, 6.0) / R_eq * v0  # divisor de tensión
    io0 = (vx0 - v0) / 8.0
    return {
        'R_eq [Ω]': R_eq,
        'τ [s]': tau,
        'vx(0) [V]': vx0,
        'io(0) [A]': io0,
        'vC(4 s) [V]': v0 * math.exp(-4.0 / tau),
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

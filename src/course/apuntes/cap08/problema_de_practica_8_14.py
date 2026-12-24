"""Problema de práctica 8.14 (Alexander y Sadiku, 3.ª ed., sección 8.10, p. 351): el dual de dos mallas.

Figura 8.46: la fuente de 50 mA en la malla 1; el capacitor de 3 F en serie con el resistor de 10 Ω, compartidos
por las mallas 1 y 2; el inductor de 4 H, sólo en la malla 2. El dual (figura 8.47): una fuente de 50 mV en el
nodo 1; el inductor de 3 H en paralelo con 0.1 Ω (10 S) entre los nodos 1 y 2; el capacitor de 4 F del nodo 2 a
tierra. Con la fuente apagada, el original es un RLC en serie (10 Ω, 4 H, 3 F) y el dual, uno en paralelo
(0.1 Ω, 3 H, 4 F): mismos α y ω0. Valores finales: 50 mA en el inductor y 50 mV en el capacitor del dual.

Respuesta del libro: el circuito de la figura 8.47.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is, C, R, L = 50e-3, 3.0, 10.0, 4.0  # A, F, Ω, H: el original
    Vd, Ld, Rd, Cd = Is, C, 1 / R, L  # el dual: los mismos números, con las magnitudes duales
    return {
        'fuente de tensión [mV]': Vd * 1e3,
        'inductor [H]': Ld,
        'resistor [Ω]': Rd,
        'capacitor [F]': Cd,
        'α del original [Np/s]': R / (2 * L),  # serie
        'α del dual [Np/s]': 1 / (2 * Rd * Cd),  # paralelo
        'ω0 del original [rad/s]': 1 / math.sqrt(L * C),
        'ω0 del dual [rad/s]': 1 / math.sqrt(Ld * Cd),
        'iL(∞) del original [mA]': Is * 1e3,  # el capacitor abierto: la fuente alimenta sólo el inductor
        'vC(∞) del dual [mV]': Vd * 1e3,  # el inductor en cortocircuito: el capacitor toma la tensión de la fuente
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

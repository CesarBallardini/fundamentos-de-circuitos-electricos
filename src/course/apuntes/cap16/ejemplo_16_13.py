"""Ejemplo 16.13 (Alexander y Sadiku, 3.ª ed., sección 16.6, p. 739): estabilidad con una fuente controlada.

Un circuito de dos lazos: la fuente Vi y un resistor R en el primero, un capacitor 1/(sC) compartido, y en el
segundo otro resistor R y una fuente de tensión controlada kI1. El determinante de la matriz de lazos es
Δ = (R + 1/(sC))² − (k + 1/(sC))/(sC); multiplicado por (sC)²,

    (sRC + 1)² − (k·sC + 1) = s·(R²C²·s + 2RC − kC)

y el factor s se cancela con el de (sC)²: queda un único polo p = (k − 2R)/(R²C), estable si k < 2R. El libro lo
resuelve en forma literal; para calcular se usan datos supuestos: R = 1 Ω, C = 1 F, y k = 1 Ω y 3 Ω.

Respuesta del libro: p = (k − 2R)/(R²C); el circuito es estable si k < 2R.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, Cap = 1.0, 1.0  # datos supuestos

    def polo(k):
        """El polo: la raíz de (sRC + 1)² − (k·sC + 1), sin la raíz en s = 0."""
        q = np.polysub(np.polymul([R * Cap, 1.0], [R * Cap, 1.0]), [k * Cap, 1.0])  # [R²C², 2RC − kC, 0]
        return float(-q[1] / q[0])

    return {
        'polo, k de 1 Ω [1/s]': polo(1.0),
        'polo, k de 3 Ω [1/s]': polo(3.0),
        'k límite [Ω]': 2.0 * R,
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

"""Problema 8.23 (Alexander y Sadiku, 3.ª ed., sección 8.4): capacitancia para un coeficiente de amortiguamiento dado.

10 Ω, 0.5 H, C y 10 mF en paralelo; se busca C para que α = 1 Np/s. Los dos capacitores en paralelo suman
Ct = C + 10 mF, y en el RLC paralelo α = 1/(2R·Ct). Se calcula también ω0 = 1/√(L·Ct), que resulta mayor que α
(subamortiguado).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L = 10.0, 0.5  # Ω, H
    alfa = 1.0  # Np/s
    total = 1 / (2 * R * alfa)  # F: capacitancia total
    return {'C [mF]': (total - 10e-3) * 1e3, 'ω0 [rad/s]': 1 / math.sqrt(L * total)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

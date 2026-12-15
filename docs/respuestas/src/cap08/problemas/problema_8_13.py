"""Problema 8.13 (Alexander y Sadiku, 3.ª ed., sección 8.3): resistencia para amortiguamiento crítico.

Entre dos bornes, en serie, 60 Ω en paralelo con R, 0.01 F y 4 H. En el lazo serie, R/2L = 1/√(LC) da una
resistencia total Req = 2√(L/C); después, 60R/(60 + R) = Req se despeja para R.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L, C = 4.0, 0.01  # H, F
    req = 2 * math.sqrt(L / C)  # Ω: α = ω0
    resistencia = 60 * req / (60 - req)  # 60 ∥ R = Req
    return {'Req [Ω]': req, 'R [Ω]': resistencia}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

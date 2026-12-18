"""Ejemplo 11.14 (Alexander y Sadiku, 3.ª ed., sección 11.7, p. 480): potencia compleja de dos cargas en paralelo.

Figura 11.26: la fuente de 120∠10° V rms alimenta Z1 = 60∠−30° Ω y Z2 = 40∠45° Ω en paralelo. Cada carga
absorbe Sk = Vrms²/Zk* (ecuación 11.46) y la fuente entrega la suma; |S| no es la suma de los módulos. fp = P/|S|.

Respuesta del libro: S1 = 207.85 − j120 VA, S2 = 254.6 + j254.6 VA, S = 462.4 + j134.6 VA, |S| = 481.6 VA, fp = 0.96
atrasado.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = cmath.rect(120, math.radians(10))  # V rms
    Z1 = cmath.rect(60, math.radians(-30))  # Ω
    Z2 = cmath.rect(40, math.radians(45))  # Ω
    S1 = abs(V) ** 2 / Z1.conjugate()
    S2 = abs(V) ** 2 / Z2.conjugate()
    S = S1 + S2
    return {
        'S1 [VA]': S1,
        'S2 [VA]': S2,
        'S total [VA]': S,
        '|S| [VA]': abs(S),
        'fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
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

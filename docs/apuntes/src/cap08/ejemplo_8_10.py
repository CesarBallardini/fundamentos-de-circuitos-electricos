"""Ejemplo 8.10 (Alexander y Sadiku, 3.ª ed., sección 8.7, pp. 341–343): dos inductores.

Una fuente 7u(t) V alimenta 3 Ω y 1/2 H (corriente i1) hasta el nodo de salida, con 1 Ω (tensión vo) y 1/5 H a
tierra. La ecuación característica es el determinante de las ecuaciones de lazo con s en lugar de d/dt,
(4 + s/2)(1 + s/5) − 1 = 0. En 0+ las corrientes de los inductores son nulas: vo(0+) = 0 y
dvo/dt(0+) = 1·di1/dt = 7/(1/2); al final el inductor de 1/5 H pone vo en cero y por i1 circulan 7/3 A.

Respuesta del libro: vo(t) = 2(e^(−3t) − e^(−10t)) V; i1(t) = 7/3 − (4/3)e^(−3t) − e^(−10t) A.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, R1, L1, R2, L2 = 7.0, 3.0, 0.5, 1.0, 0.2  # V, Ω, H, Ω, H
    # Determinante de las ecuaciones de lazo: (R1 + R2 + L1·s)(R2 + L2·s) − R2² = a2·s² + a1·s + a0.
    a2 = L1 * L2
    a1 = (R1 + R2) * L2 + R2 * L1
    a0 = (R1 + R2) * R2 - R2**2
    raiz = math.sqrt(a1**2 - 4 * a2 * a0)
    s1, s2 = (-a1 + raiz) / (2 * a2), (-a1 - raiz) / (2 * a2)
    vo0 = R2 * (0.0 - 0.0)  # las corrientes de los inductores arrancan en cero
    dvo0 = R2 * ((Vs - vo0) / L1 - vo0 / L2)  # di1/dt − di2/dt
    a = (dvo0 - s2 * vo0) / (s1 - s2)  # vo = A·e^(s1 t) + B·e^(s2 t), con vo(∞) = 0
    return {
        's1 [1/s]': s1,
        's2 [1/s]': s2,
        'vo(0+) [V]': vo0,
        'dvo/dt(0+) [V/s]': dvo0,
        'vo(∞) [V]': 0.0,
        'A [V]': a,
        'B [V]': vo0 - a,
        'i1(∞) [A]': Vs / R1,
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

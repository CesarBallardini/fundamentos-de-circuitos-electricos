"""Problema de práctica 8.6 (Alexander y Sadiku, 3.ª ed., sección 8.4, p. 331): un RLC en paralelo sin su fuente.

Figura 8.17: la fuente de 2 A alimenta, a través de un interruptor que se abre en t = 0, el resistor de 20 Ω, el
inductor de 10 H y el capacitor de 4 mF (tensión v), en paralelo. En t < 0 el inductor en cortocircuito conduce los
2 A y v = 0; después queda un RLC en paralelo sin fuente con i(0) = 2 A (hacia abajo) y dv(0)/dt = −i(0)/C.

Respuesta del libro: v(t) = 66.67(e^(−10t) − e^(−2.5t)) V.
"""

import math
import sys


def coeficientes(alfa, omega0, x0, dx0):
    """Coeficientes de x(t) − x(∞), con x0 y dx0 su valor y su derivada en 0+.

    Sobreamortiguado: A1·e^(s1·t) + A2·e^(s2·t), con s1 = −α + √(α² − ω0²) la raíz lenta.
    Crítico: (A1 + A2·t)·e^(−αt). Subamortiguado: (B1·cos ωd·t + B2·sen ωd·t)·e^(−αt).
    """
    if math.isclose(alfa, omega0):
        return x0, dx0 + alfa * x0
    if alfa > omega0:
        raiz = math.sqrt(alfa**2 - omega0**2)
        s1, s2 = -alfa + raiz, -alfa - raiz
        a1 = (dx0 - s2 * x0) / (s1 - s2)
        return a1, x0 - a1
    omega_d = math.sqrt(omega0**2 - alfa**2)
    return x0, (dx0 + alfa * x0) / omega_d


def valor(alfa, omega0, c1, c2, t):
    """x(t) − x(∞) con los coeficientes de coeficientes(), en el instante t."""
    if math.isclose(alfa, omega0):
        return (c1 + c2 * t) * math.exp(-alfa * t)
    if alfa > omega0:
        raiz = math.sqrt(alfa**2 - omega0**2)
        return c1 * math.exp((-alfa + raiz) * t) + c2 * math.exp((-alfa - raiz) * t)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    return math.exp(-alfa * t) * (c1 * math.cos(omega_d * t) + c2 * math.sin(omega_d * t))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is, R, L, C = 2.0, 20.0, 10.0, 4e-3  # A, Ω, H, F
    i0, v0 = Is, 0.0  # t < 0: el inductor en cortocircuito conduce toda la corriente
    dv0 = -(v0 + R * i0) / (R * C)  # (8.38)
    alfa = 1 / (2 * R * C)
    omega0 = 1 / math.sqrt(L * C)
    raiz = math.sqrt(alfa**2 - omega0**2)
    s1, s2 = -alfa + raiz, -alfa - raiz
    a1, a2 = coeficientes(alfa, omega0, v0, dv0)  # v = A1·e^(s1·t) + A2·e^(s2·t)
    return {
        'i(0) [A]': i0,
        'dv/dt(0+) [V/s]': dv0,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        's1 [1/s]': s1,
        's2 [1/s]': s2,
        'A1 [V]': a1,
        'A2 [V]': a2,
        'v(0.2 s) [V]': valor(alfa, omega0, a1, a2, 0.2),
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

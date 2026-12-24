"""Problema de práctica 8.5 (Alexander y Sadiku, 3.ª ed., sección 8.4, p. 330): un RLC en paralelo crítico.

Figura 8.13 con R = 2 Ω, L = 0.4 H, C = 25 mF, v(0) = 0 e i(0) = 3 A (hacia abajo por el inductor):
α = 1/(2RC), ω0 = 1/√(LC) y dv(0)/dt = −(v(0) + R·i(0))/(RC), la ecuación (8.38).

Respuesta del libro: v(t) = −120te^(−10t) V.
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
    R, L, C, v0, i0 = 2.0, 0.4, 25e-3, 0.0, 3.0  # Ω, H, F, V, A
    alfa = 1 / (2 * R * C)
    omega0 = 1 / math.sqrt(L * C)
    dv0 = -(v0 + R * i0) / (R * C)  # (8.38)
    a1, a2 = coeficientes(alfa, omega0, v0, dv0)  # v = (A1 + A2·t)e^(−αt)
    return {
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'dv/dt(0) [V/s]': dv0,
        'A1 [V]': a1,
        'A2 [V/s]': a2,
        'v(0.1 s) [V]': valor(alfa, omega0, a1, a2, 0.1),
        'v(0.3 s) [V]': valor(alfa, omega0, a1, a2, 0.3),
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

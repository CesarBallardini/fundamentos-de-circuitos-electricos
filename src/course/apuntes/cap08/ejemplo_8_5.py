"""Ejemplo 8.5 (Alexander y Sadiku, 3.ª ed., sección 8.4, pp. 328–329): un RLC paralelo con tres resistores.

RLC paralelo sin fuente con L = 1 H, C = 10 mF, v(0) = 5 V e i(0) = 0, para R = 1.923 Ω, 5 Ω y 6.25 Ω.
α = 1/(2RC), ω0 = 1/√(LC) = 10 rad/s y dv(0)/dt = −(v(0) + R·i(0))/(RC), la ecuación (8.38).

Respuesta del libro: v = −0.2083e^(−2t) + 5.208e^(−50t) V (R = 1.923 Ω); v = (5 − 50t)e^(−10t) V (R = 5 Ω);
v = (5 cos 6t − 6.667 sen 6t)e^(−8t) V (R = 6.25 Ω). Los valores de v en 0.05 s son los de esas fórmulas, con
los coeficientes sin redondear (la netlist los compara con la simulación).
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
    L, C, v0, i0 = 1.0, 10e-3, 5.0, 0.0  # H, F, V, A
    omega0 = 1 / math.sqrt(L * C)
    resultado = {}
    for R, nombres, unidad in ((1.923, 'A', 'V'), (5.0, 'A', 'V/s'), (6.25, 'B', 'V')):
        alfa = 1 / (2 * R * C)
        dv0 = -(v0 + R * i0) / (R * C)  # (8.38)
        c1, c2 = coeficientes(alfa, omega0, v0, dv0)  # v(∞) = 0
        resultado[f'{nombres}1 (R = {R:g} Ω) [V]'] = c1
        resultado[f'{nombres}2 (R = {R:g} Ω) [{unidad}]'] = c2
        resultado[f'v(0.05 s) (R = {R:g} Ω) [V]'] = valor(alfa, omega0, c1, c2, 0.05)
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

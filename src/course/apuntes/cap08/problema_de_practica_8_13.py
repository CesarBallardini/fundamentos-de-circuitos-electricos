"""Problema de práctica 8.13 (Alexander y Sadiku, 3.ª ed., sección 8.9, p. 349): el problema 8.7 simulado.

El circuito de la figura 8.21 (problema de práctica 8.7): v = 10 + e^(−αt)(A cos ωd·t + B sen ωd·t) con α = 2,
ωd = √12, A = −2 y B = −2/√3. La derivada es proporcional a sen ωd·t, de modo que el máximo de v está en
t = π/ωd y vale 10 + 2e^(−απ/ωd).

Respuesta del libro: la curva de la figura 8.43 (simulación con PSpice entre 0 y 2 s).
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
    v0, v_inf, L, R, C = 8.0, 10.0, 2.5, 10.0, 1 / 40  # V, V, H, Ω, F
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    a, b = coeficientes(alfa, omega0, v0 - v_inf, 0.0)  # dv(0+)/dt = i(0)/C = 0
    t_max = math.pi / omega_d
    return {
        't del máximo [s]': t_max,
        'v máxima [V]': v_inf + valor(alfa, omega0, a, b, t_max),
        'v(0.5 s) [V]': v_inf + valor(alfa, omega0, a, b, 0.5),
        'v(2 s) [V]': v_inf + valor(alfa, omega0, a, b, 2.0),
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

"""Problema de práctica 8.11 (Alexander y Sadiku, 3.ª ed., sección 8.8, p. 346): dos etapas RC y un seguidor.

Figura 8.34: R1 lleva vs al nodo 1, con C1 a tierra; el nodo 1 entra al amplificador operacional conectado como
seguidor, cuya salida alimenta por R2 la salida vo, con C2 a tierra. Con vs = 4u(t) V, R1 = R2 = 10 kΩ,
C1 = 20 µF y C2 = 100 µF: v1 = 4(1 − e^(−t/τ1)) y τ2·dvo/dt + vo = v1, con τ1 = R1·C1 y τ2 = R2·C2; la ecuación
característica es (τ1·s + 1)(τ2·s + 1) = 0. vo(0) = 0, dvo(0)/dt = (v1(0) − vo(0))/τ2 = 0, vo(∞) = 4 V.

Respuesta del libro: vo(t) = 4 − 5e^(−t) + e^(−5t) V, t > 0.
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
    Vs, R1, R2, C1, C2 = 4.0, 10e3, 10e3, 20e-6, 100e-6  # V, Ω, Ω, F, F
    tau1, tau2 = R1 * C1, R2 * C2
    # (τ1·s + 1)(τ2·s + 1) = τ1·τ2·s² + (τ1 + τ2)·s + 1
    alfa = (tau1 + tau2) / (2 * tau1 * tau2)
    omega0 = 1 / math.sqrt(tau1 * tau2)
    raiz = math.sqrt(alfa**2 - omega0**2)
    vo0, dvo0, vo_inf = 0.0, 0.0, Vs
    a1, a2 = coeficientes(alfa, omega0, vo0 - vo_inf, dvo0)  # A1 con e^(s1·t), la raíz lenta
    return {
        'τ1 [s]': tau1,
        'τ2 [s]': tau2,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        's1 [1/s]': -alfa + raiz,
        's2 [1/s]': -alfa - raiz,
        'vo(∞) [V]': vo_inf,
        'A1 [V]': a1,
        'A2 [V]': a2,
        'vo(1 s) [V]': vo_inf + valor(alfa, omega0, a1, a2, 1.0),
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

"""Problema de práctica 8.1 (Alexander y Sadiku, 3.ª ed., sección 8.2, p. 316): valores iniciales y finales.

Figura 8.4: la fuente de 24 V alimenta por el inductor de 0.4 H (corriente i hacia la izquierda) el resistor de
10 Ω, que un interruptor pone en cortocircuito al cerrarse en t = 0; del otro extremo, a tierra, el resistor de 2 Ω
y el capacitor de 1/20 F (tensión v) en paralelo. Antes, i = 24/(10 + 2) y v = 2i; en 0+, iC = i − v/2 y
vL = 24 − v; al final, i = 24/2 y v = 24 V. Con el 10 Ω anulado, v'' + 10v' + 50v = 1200.

Respuesta del libro: a) 2 A, 4 V; b) 50 A/s, 0 V/s; c) 12 A, 24 V.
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
    Vs, R10, R2, L, C = 24.0, 10.0, 2.0, 0.4, 1 / 20  # V, Ω, Ω, H, F
    i0 = Vs / (R10 + R2)  # t < 0: inductor en cortocircuito, capacitor abierto
    v0 = R2 * i0
    dv0 = (i0 - v0 / R2) / C  # en 0+ el capacitor toma lo que el resistor de 2 Ω no toma
    di0 = (Vs - v0) / L  # LTK con el resistor de 10 Ω en cortocircuito
    i_inf, v_inf = Vs / R2, Vs
    # Para t > 0: i = v/R2 + C·dv/dt y Vs = L·di/dt + v dan LC·v'' + (L/R2)·v' + v = Vs.
    alfa = 1 / (2 * R2 * C)
    omega0 = 1 / math.sqrt(L * C)
    c1, c2 = coeficientes(alfa, omega0, v0 - v_inf, dv0)
    return {
        'i(0+) [A]': i0,
        'v(0+) [V]': v0,
        'di/dt(0+) [A/s]': di0,
        'dv/dt(0+) [V/s]': dv0,
        'i(∞) [A]': i_inf,
        'v(∞) [V]': v_inf,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'v(0.2 s) [V]': v_inf + valor(alfa, omega0, c1, c2, 0.2),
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

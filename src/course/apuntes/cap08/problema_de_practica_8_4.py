"""Problema de práctica 8.4 (Alexander y Sadiku, 3.ª ed., sección 8.3, p. 326): un conmutador que pasa de a a b.

Figura 8.12: la fuente de 50 V con el resistor de 10 Ω llega a la posición a; la posición b lleva al capacitor de
1/9 F, en serie con el resistor de 5 Ω a tierra; el contacto común va al inductor de 1 H (i hacia abajo). En t < 0
el inductor conduce 50/10 A y el capacitor, que no tiene un camino cerrado, está descargado (es lo que supone la
respuesta del libro). Para t > 0 queda un lazo serie de 5 Ω, 1 H y 1/9 F con L·di/dt(0+) = −(R·i(0) + v(0)).

Respuesta del libro: i(t) = e^(−2.5t)(5 cos 1.6583t − 7.5378 sen 1.6583t) A.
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
    Vs, R10, R5, L, C = 50.0, 10.0, 5.0, 1.0, 1 / 9  # V, Ω, Ω, H, F
    i0 = Vs / R10  # t < 0: el inductor en cortocircuito
    v0 = 0.0  # el capacitor, sin camino cerrado, descargado
    di0 = -(R5 * i0 + v0) / L  # LTK del lazo en 0+
    alfa = R5 / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    b1, b2 = coeficientes(alfa, omega0, i0, di0)
    return {
        'i(0) [A]': i0,
        'di/dt(0+) [A/s]': di0,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'ωd [rad/s]': omega_d,
        'B1 [A]': b1,
        'B2 [A]': b2,
        'i(0.5 s) [A]': valor(alfa, omega0, b1, b2, 0.5),
        'i(1 s) [A]': valor(alfa, omega0, b1, b2, 1.0),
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

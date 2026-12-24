"""Problema de práctica 8.10 (Alexander y Sadiku, 3.ª ed., sección 8.7, p. 343): dos capacitores y dos resistores.

Figura 8.32: la fuente 5u(t) V alimenta por un resistor de 1 Ω el nodo v1, con el capacitor de 1/2 F a tierra; un
segundo resistor de 1 Ω (vo, positiva del lado de v1) lleva al nodo v2, con el capacitor de 1/3 F a tierra. Con la
fuente apagada, las LCK con las derivadas reemplazadas por s dan (2 + s/2)(1 + s/3) − 1 = 0, es decir
s² + 7s + 6 = 0. vo(0+) = 0, dvo(0+)/dt = dv1/dt − dv2/dt = 5/(1/2) − 0, vo(∞) = 0.

Respuesta del libro: vo(t) = 2(e^(−t) − e^(−6t)) V, t > 0.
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
    Vs, R1, C1, R2, C2 = 5.0, 1.0, 0.5, 1.0, 1 / 3  # V, Ω, F, Ω, F
    # Determinante de las LCK con la fuente apagada: (1/R1 + 1/R2 + C1·s)(1/R2 + C2·s) − 1/R2² = 0.
    a = C1 * C2
    b = (1 / R1 + 1 / R2) * C2 + C1 / R2
    c = (1 / R1 + 1 / R2) / R2 - 1 / R2**2
    alfa, omega0 = b / (2 * a), math.sqrt(c / a)
    raiz = math.sqrt(alfa**2 - omega0**2)
    vo0 = 0.0  # los dos capacitores descargados
    dvo0 = Vs / (R1 * C1)  # en 0+ el capacitor de 1/2 F toma Vs/R1 y el de 1/3 F, nada: dv2/dt = 0
    k1, k2 = coeficientes(alfa, omega0, vo0, dvo0)  # vo(∞) = 0
    return {
        's1 [1/s]': -alfa + raiz,
        's2 [1/s]': -alfa - raiz,
        'vo(0+) [V]': vo0,
        'dvo/dt(0+) [V/s]': dvo0,
        'A [V]': k1,
        'B [V]': k2,
        'vo(0.5 s) [V]': valor(alfa, omega0, k1, k2, 0.5),
        'vo(2 s) [V]': valor(alfa, omega0, k1, k2, 2.0),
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

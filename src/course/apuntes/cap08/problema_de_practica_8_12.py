"""Problema de práctica 8.12 (Alexander y Sadiku, 3.ª ed., sección 8.9, p. 348): un pulso en un RLC en paralelo.

Figura 8.38 con el pulso de la figura 8.35a): vs vale 12 V entre 0 y 2 s y alimenta por el resistor de 5 Ω un
nodo con el capacitor de 1 mF y el inductor de 2 H (i hacia abajo) a tierra. Con el equivalente de Norton,
vs/5 en paralelo con 5 Ω, queda un RLC en paralelo: α = 1/(2RC), ω0 = 1/√(LC). Entre 0 y 2 s, i parte de 0 con
di/dt(0) = v(0)/L = 0 hacia 12/5 A; desde 2 s, sin fuente, hacia 0, con i(2) y di/dt(2) = v(2)/L.

Respuesta del libro: la curva de la figura 8.39 (simulación con PSpice).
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


def tramo(alfa, omega0, i_ini, di_ini, i_fin, t):
    """i(t) y di/dt(t) de un tramo que parte de (i_ini, di_ini) hacia i_fin; t medido desde el inicio del tramo."""
    raiz = math.sqrt(alfa**2 - omega0**2)  # sobreamortiguado
    s1, s2 = -alfa + raiz, -alfa - raiz
    a1, a2 = coeficientes(alfa, omega0, i_ini - i_fin, di_ini)
    i = i_fin + a1 * math.exp(s1 * t) + a2 * math.exp(s2 * t)
    di = s1 * a1 * math.exp(s1 * t) + s2 * a2 * math.exp(s2 * t)
    return i, di


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V, T, R, C, L = 12.0, 2.0, 5.0, 1e-3, 2.0  # V, s, Ω, F, H
    alfa = 1 / (2 * R * C)
    omega0 = 1 / math.sqrt(L * C)
    raiz = math.sqrt(alfa**2 - omega0**2)

    def i(t):
        if t <= T:
            return tramo(alfa, omega0, 0.0, 0.0, V / R, t)[0]
        i_T, di_T = tramo(alfa, omega0, 0.0, 0.0, V / R, T)
        return tramo(alfa, omega0, i_T, di_T, 0.0, t - T)[0]

    return {
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        's1 [1/s]': -alfa + raiz,
        's2 [1/s]': -alfa - raiz,
        'i final del pulso [A]': V / R,
        'i(1 s) [A]': i(1.0),
        'i(2 s) [A]': i(2.0),
        'i(3 s) [A]': i(3.0),
        'i(4 s) [A]': i(4.0),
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

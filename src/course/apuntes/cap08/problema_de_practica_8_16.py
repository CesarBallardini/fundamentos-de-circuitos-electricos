"""Problema de práctica 8.16 (Alexander y Sadiku, 3.ª ed., sección 8.11, p. 355): el capacitor del encendido.

Figura 8.52: la batería de 12 V, el resistor de 4 Ω, el capacitor de 1 µF (vC) en paralelo con el interruptor que
se abre en t = 0, y la bobina de 8 mH. vC(0) = 0, i(0) = 3 A, dvC(0+)/dt = i(0)/C, vC(∞) = 12 V; RLC en serie con
α = R/(2L) y ωd = √(1/(LC) − α²): vC = 12 + e^(−αt)(A cos ωd·t + B sen ωd·t).

Respuesta del libro: vC(t) = 12 − 12e^(−250t) cos 11 180t + 267.7e^(−250t) sen 11 180t V.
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
    Vs, R, C, L = 12.0, 4.0, 1e-6, 8e-3  # V, Ω, F, H
    i0, vc0, vc_inf = Vs / R, 0.0, Vs
    dvc0 = i0 / C  # la corriente del lazo carga el capacitor
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    a, b = coeficientes(alfa, omega0, vc0 - vc_inf, dvc0)
    return {
        'dvC/dt(0+) [V/s]': dvc0,
        'α [Np/s]': alfa,
        'ωd [rad/s]': omega_d,
        'A [V]': a,
        'B [V]': b,
        'vC(50 µs) [V]': vc_inf + valor(alfa, omega0, a, b, 50e-6),
        'vC(100 µs) [V]': vc_inf + valor(alfa, omega0, a, b, 100e-6),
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

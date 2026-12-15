"""Ejemplo 8.9 (Alexander y Sadiku, 3.ª ed., sección 8.7, pp. 339–341): un circuito general de segundo orden.

La fuente de 12 V alimenta por 4 Ω y 1 H (corriente i) un nodo con el capacitor de 1/2 F (tensión v) a tierra; en
t = 0 un interruptor conecta también 2 Ω de ese nodo a tierra. Con i(0) = 0 y v(0) = 12 V, las ecuaciones de estado
L·di/dt = 12 − 4i − v y C·dv/dt = i − v/2 dan s² + 5s + 6 = 0; cada variable es
x(∞) + A1·e^(s1·t) + A2·e^(s2·t), con s1 = −2 y s2 = −3.

Respuesta del libro: v(t) = 4 + 12e^(−2t) − 4e^(−3t) V; i(t) = 2 − 6e^(−2t) + 4e^(−3t) A.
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


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, R1, R2, L, C = 12.0, 4.0, 2.0, 1.0, 0.5  # V, Ω, Ω, H, F
    i0, v0 = 0.0, Vs  # t < 0: el capacitor abierto corta la corriente
    di0 = (Vs - R1 * i0 - v0) / L
    dv0 = (i0 - v0 / R2) / C  # en 0+ el capacitor entrega la corriente del resistor de 2 Ω
    i_inf = Vs / (R1 + R2)
    v_inf = R2 * i_inf
    # s² + a1·s + a0 = 0, con a1 = −traza y a0 = det de la matriz de estado.
    a1 = R1 / L + 1 / (R2 * C)
    a0 = (R1 / (R2 * C) + 1 / C) / L
    alfa, omega0 = a1 / 2, math.sqrt(a0)
    raiz = math.sqrt(alfa**2 - omega0**2)
    va1, va2 = coeficientes(alfa, omega0, v0 - v_inf, dv0)
    ib1, ib2 = coeficientes(alfa, omega0, i0 - i_inf, di0)
    return {
        'i(0+) [A]': i0,
        'v(0+) [V]': v0,
        'di/dt(0+) [A/s]': di0,
        'dv/dt(0+) [V/s]': dv0,
        'i(∞) [A]': i_inf,
        'v(∞) [V]': v_inf,
        's1 [1/s]': -alfa + raiz,
        's2 [1/s]': -alfa - raiz,
        'A1 [V]': va1,
        'A2 [V]': va2,
        'B1 [A]': ib1,
        'B2 [A]': ib2,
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

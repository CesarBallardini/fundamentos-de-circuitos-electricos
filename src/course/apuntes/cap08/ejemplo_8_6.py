"""Ejemplo 8.6 (Alexander y Sadiku, 3.ª ed., sección 8.4, pp. 330–331): un RLC paralelo que queda sin fuente.

La fuente de 40 V y 30 Ω llegan al nodo p, que un interruptor pone a tierra en t = 0; 0.4 H van de p al nodo n
(la corriente i, hacia la izquierda, de n a p), y de n a tierra hay 50 Ω y 20 µF (tensión v). Antes, en cd, la
corriente de la fuente recorre el inductor y el resistor de 50 Ω. Después queda un RLC paralelo sin fuente, con
dv(0)/dt de la ecuación (8.38).

Respuesta del libro: v(t) = −5.156e^(−854t) + 30.16e^(−146t) V (con ω0 redondeado a 354; con ω0 = 353.6, los
coeficientes son −5.18 y 30.18).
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
    Vs, R1, R, L, C = 40.0, 30.0, 50.0, 0.4, 20e-6  # V, Ω, Ω, H, F
    i0 = -Vs / (R1 + R)  # A: t < 0, la corriente va de p a n, contra el sentido de i
    v0 = -R * i0  # V
    dv0 = -(v0 + R * i0) / (R * C)  # (8.38)
    alfa = 1 / (2 * R * C)
    omega0 = 1 / math.sqrt(L * C)
    raiz = math.sqrt(alfa**2 - omega0**2)
    a_lento, a_rapido = coeficientes(alfa, omega0, v0, dv0)
    return {
        'i(0) [A]': i0,
        'v(0) [V]': v0,
        'dv/dt(0) [V/s]': dv0,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        's1 [1/s]': -alfa - raiz,
        's2 [1/s]': -alfa + raiz,
        'A1 [V]': a_rapido,
        'A2 [V]': a_lento,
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

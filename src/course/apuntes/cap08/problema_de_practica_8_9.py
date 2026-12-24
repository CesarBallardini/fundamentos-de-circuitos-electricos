"""Problema de práctica 8.9 (Alexander y Sadiku, 3.ª ed., sección 8.7, p. 341): una fuente de corriente que se conecta.

Figura 8.28: entre el nodo superior y tierra hay tres ramas: el resistor de 10 Ω en serie con el capacitor de
1/20 F (tensión v), la fuente de 2 A en serie con un interruptor que se cierra en t = 0, y el resistor de 4 Ω en
serie con el inductor de 2 H (i hacia abajo). En t < 0 todo está en reposo. En 0+ los 2 A entran a la rama del
capacitor; el nodo queda a 10·2 V y esa tensión cae en el inductor. Con la fuente apagada (abierta) queda un lazo
serie de 14 Ω, 2 H y 1/20 F. Finales: i = 2 A y v = 4·2 V.

Respuesta del libro: v(t) = 8(1 − e^(−5t)) V, i(t) = 2(1 − e^(−5t)) A.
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
    Is, R10, C, R4, L = 2.0, 10.0, 1 / 20, 4.0, 2.0  # A, Ω, F, Ω, H
    v0, i0 = 0.0, 0.0  # en reposo
    dv0 = Is / C  # en 0+ la rama del inductor no toma corriente: los 2 A van al capacitor
    di0 = (R10 * Is + v0 - R4 * i0) / L  # la tensión del nodo, 10·2 + v(0), cae en el inductor
    v_inf, i_inf = R4 * Is, Is  # el capacitor abierto y el inductor en cortocircuito
    alfa = (R10 + R4) / (2 * L)  # lazo serie con la fuente abierta
    omega0 = 1 / math.sqrt(L * C)
    raiz = math.sqrt(alfa**2 - omega0**2)
    a1, a2 = coeficientes(alfa, omega0, v0 - v_inf, dv0)
    b1, b2 = coeficientes(alfa, omega0, i0 - i_inf, di0)
    return {
        'dv/dt(0+) [V/s]': dv0,
        'di/dt(0+) [A/s]': di0,
        'v(∞) [V]': v_inf,
        'i(∞) [A]': i_inf,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        's1 [1/s]': -alfa + raiz,
        's2 [1/s]': -alfa - raiz,
        'v: coeficiente de e^(s1·t) [V]': a1,
        'v: coeficiente de e^(s2·t) [V]': a2,
        'i: coeficiente de e^(s1·t) [A]': b1,
        'i: coeficiente de e^(s2·t) [A]': b2,
        'v(0.2 s) [V]': v_inf + valor(alfa, omega0, a1, a2, 0.2),
        'i(0.2 s) [A]': i_inf + valor(alfa, omega0, b1, b2, 0.2),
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

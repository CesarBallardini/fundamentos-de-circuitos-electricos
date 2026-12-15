"""Ejemplo 8.7 (Alexander y Sadiku, 3.ª ed., sección 8.5, pp. 333–336): respuesta escalón de un RLC serie.

La fuente de 24 V alimenta por R un inductor de 1 H (corriente i) y el capacitor de 0.25 F (tensión v), con 1 Ω en
paralelo con el capacitor que un interruptor desconecta en t = 0; se resuelve para R = 5 Ω, 4 Ω y 1 Ω. Antes,
i(0) = 24/(R + 1) y v(0) = 1·i(0); después, RLC serie con α = R/2, ω0 = 2 rad/s, dv(0)/dt = i(0)/C y
v(∞) = 24 V.

Respuesta del libro: R = 5 Ω, v = 24 + (4/3)(−16e^(−t) + e^(−4t)) V; R = 4 Ω, v = 24 − 19.2(1 + t)e^(−2t) V;
R = 1 Ω, v = 24 + (21.69 sen 1.936t − 12 cos 1.936t)e^(−0.5t) V.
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
    Vs, L, C = 24.0, 1.0, 0.25  # V, H, F
    omega0 = 1 / math.sqrt(L * C)
    resultado = {}
    for R, nombres, unidad in ((5.0, 'A', 'V'), (4.0, 'A', 'V/s'), (1.0, 'B', 'V')):
        i0 = Vs / (R + 1)  # A: t < 0, en cd
        v0 = 1 * i0  # V: la tensión del resistor de 1 Ω
        c1, c2 = coeficientes(R / (2 * L), omega0, v0 - Vs, i0 / C)  # parte transitoria v − 24
        resultado[f'i(0) (R = {R:g} Ω) [A]'] = i0
        resultado[f'v(0) (R = {R:g} Ω) [V]'] = v0
        resultado[f'{nombres}1 (R = {R:g} Ω) [V]'] = c1
        resultado[f'{nombres}2 (R = {R:g} Ω) [{unidad}]'] = c2
    resultado['v(∞) [V]'] = Vs
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

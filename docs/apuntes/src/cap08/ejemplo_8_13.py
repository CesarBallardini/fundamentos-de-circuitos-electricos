"""Ejemplo 8.13 (Alexander y Sadiku, 3.ª ed., sección 8.9, pp. 348–349): un inductor cargado pasa a un RC paralelo.

Una fuente de 4 A con 5 Ω mantiene 4 A en un inductor de 7 H (corriente i, hacia abajo); un interruptor lo pasa,
en t = 0, a un paralelo con el capacitor de 1/42 F descargado y 6 Ω. RLC paralelo sin fuente: α = 1/(2RC),
ω0 = 1/√(LC), y como v(0) = 0 la corriente arranca con pendiente nula.

Respuesta del libro: i(t) = 4.8e^(−t) − 0.8e^(−6t) A (la curva de PSpice); i(1 s) es el valor de esa fórmula.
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
    R, L, C = 6.0, 7.0, 1 / 42  # Ω, H, F
    i0, v0 = 4.0, 0.0  # A, V: t < 0, el inductor se lleva los 4 A y el capacitor está descargado
    alfa = 1 / (2 * R * C)
    omega0 = 1 / math.sqrt(L * C)
    raiz = math.sqrt(alfa**2 - omega0**2)
    s1, s2 = -alfa + raiz, -alfa - raiz
    a1, a2 = coeficientes(alfa, omega0, i0, v0 / L)  # di(0)/dt = v(0)/L, i(∞) = 0
    return {
        'i(0) [A]': i0,
        'v(0) [V]': v0,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        's1 [1/s]': s1,
        's2 [1/s]': s2,
        'A1 [A]': a1,
        'A2 [A]': a2,
        'i(1 s) [A]': a1 * math.exp(s1) + a2 * math.exp(s2),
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

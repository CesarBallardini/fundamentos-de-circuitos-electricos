"""Problema de práctica 8.7 (Alexander y Sadiku, 3.ª ed., sección 8.5, p. 336): respuesta escalón de un RLC en serie.

Figura 8.21: la fuente de 12 V con el resistor de 1 Ω alimenta el resistor de 2 Ω y, en la posición a del
interruptor, el capacitor de 1/40 F (tensión v); en la posición b, el capacitor queda en serie con el inductor de
2.5 H, el resistor de 10 Ω (vR, positiva del lado de la fuente) y la fuente de 10 V. En t < 0, v = 12·2/3 V e
i = 0; después, un RLC en serie con fuente: v(∞) = 10 V, dv(0+)/dt = i(0)/C = 0, α = R/(2L), ω0 = 1/√(LC). La
corriente que entra al capacitor, C·dv/dt, recorre el resistor de 10 Ω del borne + al −: vR = 10·C·dv/dt.

Respuesta del libro: v(t) = 10 − (1.1547 sen 3.464t + 2 cos 3.464t)e^(−2t) V, vR(t) = 2.31e^(−2t) sen 3.464t V.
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
    V12, R1, R2, V10, L, R, C = 12.0, 1.0, 2.0, 10.0, 2.5, 10.0, 1 / 40  # V, Ω, Ω, V, H, Ω, F
    v0 = V12 * R2 / (R1 + R2)  # t < 0: divisor de tensión, el capacitor abierto
    i0 = 0.0  # la rama del inductor está abierta en la posición a
    v_inf = V10
    dv0 = i0 / C
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    a, b = coeficientes(alfa, omega0, v0 - v_inf, dv0)  # v − 10 = e^(−αt)(A cos ωd·t + B sen ωd·t)
    # dv/dt = e^(−αt)[(ωd·B − α·A) cos ωd·t − (α·B + ωd·A) sen ωd·t]; el término en coseno es nulo (dv(0+)/dt = 0).
    k_vr = -R * C * (alfa * b + omega_d * a)  # vR = k_vr·e^(−αt)·sen ωd·t
    t = 0.5
    return {
        'v(0) [V]': v0,
        'i(0) [A]': i0,
        'v(∞) [V]': v_inf,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'ωd [rad/s]': omega_d,
        'A [V]': a,
        'B [V]': b,
        'coeficiente de vR [V]': k_vr,
        'v(0.5 s) [V]': v_inf + valor(alfa, omega0, a, b, t),
        'vR(0.5 s) [V]': k_vr * math.exp(-alfa * t) * math.sin(omega_d * t),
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

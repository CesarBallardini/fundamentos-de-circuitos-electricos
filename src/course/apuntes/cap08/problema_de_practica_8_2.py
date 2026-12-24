"""Problema de práctica 8.2 (Alexander y Sadiku, 3.ª ed., sección 8.2, p. 319): tres variables y sus derivadas.

Figura 8.7: la fuente 2u(t) A entra al nodo a, donde está el capacitor de 1/5 F (vC); el resistor de 5 Ω (vR, iR
hacia la derecha) une a con b; de b a tierra, el inductor de 2 H (iL hacia abajo) y una fuente de 3 A que saca
corriente de b. Antes, el inductor pone b a tierra y lleva −3 A; en 0+, iR = iL + 3 = 0 y el capacitor toma los
2 A; al final, iR = 2 A, iL = −1 A y vC = vR = 10 V. Con las fuentes apagadas queda un lazo serie de 5 Ω, 2 H y
1/5 F: α = R/(2L), ω0 = 1/√(LC).

Respuesta del libro: a) −3 A, 0, 0; b) 0, 10 V/s, 0; c) −1 A, 10 V, 10 V.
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
    Is, I3, R, L, C = 2.0, 3.0, 5.0, 2.0, 1 / 5  # A, A, Ω, H, F
    il0 = -I3  # t < 0: el inductor pone b a tierra y entrega los 3 A de la fuente
    vc0 = 0.0  # sin corriente por el resistor, a queda al potencial de b
    ir0 = il0 + I3  # LCK en b en 0+
    vr0 = R * ir0
    vb0 = vc0 - vr0  # tensión del inductor en 0+
    dil0 = vb0 / L
    dvc0 = (Is - ir0) / C  # LCK en a en 0+
    dvr0 = R * dil0  # iR = iL + 3, con la fuente de 3 A constante
    il_inf = Is - I3  # el inductor en cortocircuito toma lo que no saca la fuente de 3 A
    vr_inf = R * Is
    vc_inf = vr_inf  # b a tierra
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    c1, c2 = coeficientes(alfa, omega0, vc0 - vc_inf, dvc0)
    return {
        'iL(0+) [A]': il0,
        'vC(0+) [V]': vc0,
        'vR(0+) [V]': vr0,
        'diL/dt(0+) [A/s]': dil0,
        'dvC/dt(0+) [V/s]': dvc0,
        'dvR/dt(0+) [V/s]': dvr0,
        'iL(∞) [A]': il_inf,
        'vC(∞) [V]': vc_inf,
        'vR(∞) [V]': vr_inf,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'vC(1 s) [V]': vc_inf + valor(alfa, omega0, c1, c2, 1.0),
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

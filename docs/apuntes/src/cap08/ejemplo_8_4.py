"""Ejemplo 8.4 (Alexander y Sadiku, 3.ª ed., sección 8.3, pp. 324–326): un circuito subamortiguado.

La fuente de 10 V con 4 Ω alimenta, por un interruptor que se abre en t = 0, el capacitor de 0.02 F (tensión v) en
serie con 3 Ω, y 6 Ω en serie con 0.5 H (corriente i, hacia abajo). Antes, en cd, la corriente pasa por 6 Ω y el
inductor, y el capacitor toma la tensión de esa rama. Después, un lazo serie de 9 Ω, 0.5 H y 0.02 F con
L·di/dt(0+) = v(0) − 9·i(0), e i = e^(−9t)(B1 cos ωd·t + B2 sen ωd·t).

Respuesta del libro: i(t) = e^(−9t)(cos 4.359t + 0.6882 sen 4.359t) A. Los valores en 0.1 s y 0.2 s son los de esa
fórmula (los apuntes los comparan con la simulación).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, R1, R3, R6, L, C = 10.0, 4.0, 3.0, 6.0, 0.5, 0.02  # V, Ω, Ω, Ω, H, F
    i0 = Vs / (R1 + R6)  # A: t < 0, la rama del capacitor no lleva corriente
    v0 = R6 * i0  # V
    R = R3 + R6  # Ω: el lazo después de abrir
    di0 = (v0 - R * i0) / L  # A/s: LTK en 0+
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    b1, b2 = i0, (di0 + alfa * i0) / omega_d
    i01, i02 = (math.exp(-alfa * t) * (b1 * math.cos(omega_d * t) + b2 * math.sin(omega_d * t)) for t in (0.1, 0.2))
    return {
        'i(0) [A]': i0,
        'v(0) [V]': v0,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'ωd [rad/s]': omega_d,
        'B1 [A]': b1,
        'B2 [A]': b2,
        'i(0.1 s) [A]': i01,
        'i(0.2 s) [A]': i02,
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

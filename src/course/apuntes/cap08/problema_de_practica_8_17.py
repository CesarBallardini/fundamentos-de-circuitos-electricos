"""Problema de práctica 8.17 (Alexander y Sadiku, 3.ª ed., sección 8.11, p. 356): otra escalera en el suavizador.

El RLC en serie del ejemplo 8.17 (1 Ω, 1 H y 1 F, salida en el capacitor), con la escalera de la figura 8.56:
8 V entre 0 y 1 s, 7 V entre 1 y 2 s, −3 V entre 2 y 3 s, −1 V entre 3 y 4 s y cero después. Por superposición,
vo(t) = 8g(t) − g(t − 1) − 10g(t − 2) + 2g(t − 3) + g(t − 4), con g la respuesta desde el reposo a un escalón
unitario: g(t) = 1 − e^(−αt)(cos ωd·t + (α/ωd) sen ωd·t), α = 0.5, ωd = √0.75.

Respuesta del libro: la curva de la figura 8.57 (simulación con PSpice).
"""

import math
import sys

SALTOS = ((0.0, 8.0), (1.0, -1.0), (2.0, -10.0), (3.0, 2.0), (4.0, 1.0))  # (instante en s, salto en V)


def g(t, alfa, omega_d):
    """Respuesta desde el reposo a un escalón unitario aplicado en t = 0."""
    if t <= 0:
        return 0.0
    return 1 - math.exp(-alfa * t) * (math.cos(omega_d * t) + alfa / omega_d * math.sin(omega_d * t))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C = 1.0, 1.0, 1.0  # Ω, H, F
    alfa = R / (2 * L)
    omega_d = math.sqrt(1 / (L * C) - alfa**2)

    def vo(t):
        return sum(salto * g(t - t0, alfa, omega_d) for t0, salto in SALTOS)

    return {f'vo({k} s) [V]': vo(float(k)) for k in range(1, 7)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

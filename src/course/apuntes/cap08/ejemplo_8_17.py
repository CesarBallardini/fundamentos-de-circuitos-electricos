"""Ejemplo 8.17 (Alexander y Sadiku, 3.ª ed., sección 8.11, pp. 355–356): un circuito suavizador.

Una escalera de 4 V entre 0 y 1 s, 10 V entre 1 y 2 s, −2 V entre 2 y 3 s y cero después alimenta un RLC serie de
1 Ω, 1 H y 1 F, con la salida vo en el capacitor. Por superposición, vo es la suma de las respuestas a cada salto
de la escalera, con la respuesta a un escalón unitario desde el reposo
s(t) = 1 − e^(−αt)(cos ωd·t + (α/ωd) sen ωd·t).

Respuesta del libro: sólo la curva de PSpice (figura 8.57); los valores en 1, 2, 3 y 4 s son los del cálculo
exacto, que sigue esa curva.
"""

import math
import sys


def respuesta_escalon(t, alfa, omega_d):
    """Tensión del capacitor de un RLC serie ante un escalón unitario aplicado en t = 0, desde el reposo."""
    if t <= 0:
        return 0.0
    return 1 - math.exp(-alfa * t) * (math.cos(omega_d * t) + alfa / omega_d * math.sin(omega_d * t))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C = 1.0, 1.0, 1.0  # Ω, H, F
    alfa = R / (2 * L)
    omega_d = math.sqrt(1 / (L * C) - alfa**2)
    saltos = ((0.0, 4.0), (1.0, 6.0), (2.0, -12.0), (3.0, 2.0))  # (instante en s, salto de la escalera en V)
    resultado = {}
    for t in (1.0, 2.0, 3.0, 4.0):
        vo = sum(salto * respuesta_escalon(t - tk, alfa, omega_d) for tk, salto in saltos)
        resultado[f'vo({t:g} s) [V]'] = vo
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

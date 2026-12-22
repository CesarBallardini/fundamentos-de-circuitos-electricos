"""Problema de práctica 7.9 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 273): integrales con impulsos.

a) La integral sobre toda la recta de (t³ + 5t² + 10)δ(t + 3) vale el polinomio en t = −3. b) La integral entre 0 y
10 de δ(t − π)cos 3t vale cos 3π, porque π está dentro del intervalo.

Verificación: se reemplaza cada impulso por un pulso gaussiano de área 1 y ancho 1e-3 y se integra con la regla del
trapecio, en una grilla de paso 1e-4 alrededor del impulso.

Respuesta del libro: 28, −1.
"""

import math
import sys

import numpy as np


def resolver():
    """Las dos integrales por la propiedad de filtrado y con un pulso angosto de área unitaria."""
    a = (-3.0) ** 3 + 5.0 * (-3.0) ** 2 + 10.0
    b = math.cos(3.0 * math.pi)
    ancho = 1e-3

    def pulso(t):
        return np.exp(-0.5 * (t / ancho) ** 2) / (ancho * math.sqrt(2.0 * math.pi))

    t = np.linspace(-4.0, -2.0, 20_001)
    a_pulso = np.trapezoid((t**3 + 5.0 * t**2 + 10.0) * pulso(t + 3.0), t)
    t = np.linspace(0.0, 10.0, 100_001)
    b_pulso = np.trapezoid(pulso(t - math.pi) * np.cos(3.0 * t), t)
    return {'a)': a, 'b)': b, 'a) con un pulso angosto': float(a_pulso), 'b) con un pulso angosto': float(b_pulso)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

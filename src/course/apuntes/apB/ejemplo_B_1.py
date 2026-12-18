"""Ejemplo B.1 (Alexander y Sadiku, 3.ª ed., sección B.1, pp. A-10 y A-11): un número en cada cuadrante.

Los números z1 = 6 + j8, z2 = 6 − j8, z3 = −6 + j8 y z4 = −6 − j8 se ubican uno en cada cuadrante (figura B.2). Su
magnitud es r = √(x² + y²) y su ángulo, el de la ecuación (B.5a) con el cuadrante corregido: atan2(y, x) lo
corrige solo, mientras que tan⁻¹(y/x) pondría a z3 en el cuarto cuadrante. El ángulo se da entre 0° y 360°, como el
libro; z2 = 10∠306.87° es el mismo número que 10∠−53.13°, y z4 = 10∠233.13°, el mismo que 10∠−126.87°.

Respuesta del libro: 10∠53.13°, 10∠306.87°, 10∠126.87° y 10∠233.13° (formas exponenciales 10e^{jθ} con los mismos
ángulos).
"""

import cmath
import math
import sys


def a_polar(z):
    """Magnitud y ángulo en grados, entre 0° y 360°, de un número complejo."""
    return abs(z), math.degrees(cmath.phase(z)) % 360


def resolver():
    """Magnitud y ángulo de cada número, con la unidad en la clave."""
    numeros = {'a': (1, 6 + 8j), 'b': (2, 6 - 8j), 'c': (3, -6 + 8j), 'd': (4, -6 - 8j)}
    resultado = {}
    for inciso, (k, z) in numeros.items():
        r, theta = a_polar(z)
        resultado[f'{inciso}) r{k}'] = r
        resultado[f'{inciso}) θ{k} [°]'] = theta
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

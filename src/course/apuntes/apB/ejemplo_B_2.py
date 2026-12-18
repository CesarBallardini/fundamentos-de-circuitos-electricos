"""Ejemplo B.2 (Alexander y Sadiku, 3.ª ed., sección B.1, p. A-11): de polar y exponencial a rectangular.

Con la ecuación (B.6), r∠θ = r cos θ + j r sen θ. Los cuatro números son a) 12∠−60°, b) −50∠285°, c) 8e^{j10°} y
d) 20e^{−jπ/3}, este con el ángulo en radianes. El signo menos de b) multiplica a todo el número: −50∠285° es el
mismo número que 50∠105°.

Respuesta del libro: a) 6 − j10.39, b) −12.94 + j48.3, c) 7.878 + j1.389, d) 10 − j17.32.
"""

import cmath
import math
import sys


def resolver():
    """Parte real e imaginaria de cada número, con la unidad en la clave."""
    numeros = {
        'a': 12 * cmath.exp(1j * math.radians(-60)),
        'b': -50 * cmath.exp(1j * math.radians(285)),
        'c': 8 * cmath.exp(1j * math.radians(10)),
        'd': 20 * cmath.exp(-1j * math.pi / 3),  # ángulo en radianes
    }
    resultado = {}
    for inciso, z in numeros.items():
        resultado[f'{inciso}) parte real'] = z.real
        resultado[f'{inciso}) parte imaginaria'] = z.imag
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

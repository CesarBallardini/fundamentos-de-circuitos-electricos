"""Problema 9.7 (Alexander y Sadiku, 3.ª ed., sección 9.3): la identidad de Euler.

f(φ) = cos φ + j sen φ cumple f(0) = 1 y f'(φ) = −sen φ + j cos φ = j·f(φ), la ecuación de e^(jφ). Se
confirma con la serie de Taylor de e^(jφ), sumada hasta 40 términos, en varios ángulos.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    iguales = True
    for phi in (-3.0, -1.0, 0.5, 2.0, 3.0):
        serie = sum((1j * phi) ** k / math.factorial(k) for k in range(40))
        iguales = iguales and abs(complex(math.cos(phi), math.sin(phi)) - serie) < 1e-12
    return {'f(φ)': r'$e^{j\phi}$' if iguales else 'la serie no coincide'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 14.62 (Alexander y Sadiku, 3.ª ed., sección 14.8): salida de un pasaaltas con seguidor.

El pasaaltas con seguidor del problema 14.61 b), con corte en 1 kHz y una entrada de 120 mV: |H| = (f/fc)/√(1 +
(f/fc)²), y la amplitud de la salida es 0.12·|H| en 200 Hz, 2 kHz y 10 kHz.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vi, fc = 0.12, 1e3
    frecuencias = [200.0, 2e3, 10e3]
    return {
        'Vo en 200 Hz, 2 kHz y 10 kHz [V]': [Vi * (f / fc) / math.sqrt(1 + (f / fc) ** 2) for f in frecuencias],
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()

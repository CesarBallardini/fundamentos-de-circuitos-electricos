"""Problema 1.35 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía de una planta en media hora.

Figura 1.33: la planta toma 5 MW de 8:00 a 8:05, 4 MW hasta 8:10, 3 MW hasta 8:15, 8 MW hasta 8:20 y 4 MW hasta
8:30 (dos escalones de 5 min). W = Σ P·Δt, con escalones de 5 min = 1/12 h.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    potencias = [5.0, 4.0, 3.0, 8.0, 4.0, 4.0]  # MW, un valor por cada 5 min
    return {'W [MWh]': sum(potencias) * 5 / 60}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

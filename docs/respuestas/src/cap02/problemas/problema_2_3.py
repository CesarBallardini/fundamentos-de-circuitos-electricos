"""Problema 2.3 (Alexander y Sadiku, 3.ª ed., sección 2.2): radio de una barra de silicio.

Una barra cilíndrica de silicio de 4 cm de largo tiene 240 Ω. Con R = ρL/A, A = πr² y la resistividad del
silicio de la tabla 2.1 (6.4×10² Ω·m), se despeja el radio: r = √(ρL/(πR)).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    rho = 6.4e2  # resistividad del silicio, Ω·m (tabla 2.1)
    L = 0.04  # m
    R = 240.0  # Ω
    r = math.sqrt(rho * L / (math.pi * R))  # m
    return {'r [cm]': r * 100}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Ejemplo 11.3 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 462): potencia de la fuente y del resistor.

Figura 11.3: la fuente 5∠30° V (pico) alimenta un resistor de 4 Ω en serie con un capacitor de −j2 Ω. Con
I = V/(4 − j2), la fuente entrega ½Re(V I*) y el resistor absorbe ½|I|²·4: son iguales, porque el capacitor no
absorbe potencia promedio.

Respuesta del libro: I = 1.118∠56.57° A, la fuente entrega 2.5 W y el resistor absorbe 2.5 W.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = cmath.rect(5, math.radians(30))  # V, pico
    R, Zc = 4.0, -2j  # Ω
    I_lazo = V / (R + Zc)
    return {
        '|I| [A]': abs(I_lazo),
        '∠I [°]': math.degrees(cmath.phase(I_lazo)),
        'P fuente, entregada [W]': 0.5 * (V * I_lazo.conjugate()).real,
        'P 4 Ω [W]': 0.5 * abs(I_lazo) ** 2 * R,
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

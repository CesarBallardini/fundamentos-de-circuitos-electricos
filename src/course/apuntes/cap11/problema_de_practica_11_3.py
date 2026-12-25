"""Problema de práctica 11.3 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 462): fuente, resistor e inductor.

Figura 11.4: la fuente de 8∠45° V (pico, + arriba) alimenta en serie un resistor de 3 Ω y un inductor de j1 Ω. Con
I = V/(3 + j1), el resistor absorbe ½|I|²·3, el inductor no absorbe potencia promedio y la fuente entrega
½Re(V I*). Comprobación: potencia compleja de la fuente igual a la suma de la del resistor y la del inductor.

Respuesta del libro: 9.6 W (resistor), 0 W (inductor), 9.6 W (fuente).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = cmath.rect(8, math.radians(45))  # V, pico
    R, ZL = 3.0, 1j  # Ω
    Ifuente = V / (R + ZL)
    S_fuente = 0.5 * V * Ifuente.conjugate()  # entregada: I sale por el + de la fuente
    S_R = 0.5 * abs(Ifuente) ** 2 * R
    S_L = 0.5 * abs(Ifuente) ** 2 * ZL
    return {
        '|I| [A]': abs(Ifuente),
        '∠I [°]': math.degrees(cmath.phase(Ifuente)),
        'P 3 Ω [W]': S_R,
        'P inductor [W]': S_L.real,
        'P fuente, entregada [W]': S_fuente.real,
        'S fuente, entregada [VA]': S_fuente,
        'S resistor más inductor [VA]': S_R + S_L,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

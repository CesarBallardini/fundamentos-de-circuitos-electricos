"""Ejemplo 2.12 (Alexander y Sadiku, 3.ª ed., sección 2.6): resistores en serie y en paralelo, divisores.

Circuito de la figura 2.42a: fuente de 12 V (+ arriba), resistor de 4 Ω (corriente i) hasta el nodo a y, de a a la
referencia b, los resistores de 6 Ω y 3 Ω en paralelo; io es la corriente por el de 3 Ω y vo la tensión de a.

Planteo MNA del circuito original: incógnitas vs, va y la corriente iV por la fuente (de + a −, por dentro).
La reducción del libro (6 ∥ 3 = 2 Ω, divisor de tensión y divisor de corriente) se calcula aparte y se imprime
junto al resultado del MNA: las dos dan lo mismo. La suma de las potencias absorbidas es cero.

Respuesta del libro: vo = 4 V, io = 4/3 A, potencia en el resistor de 3 Ω: 5.333 W.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema MNA A·x = b, lo resuelve, aplica la reducción del libro y devuelve las magnitudes."""
    # fmt: off
    #              vs     va                 iV
    A = np.array([[1/4,  -1/4,               1.0],   # nodo s
                  [-1/4,  1/4 + 1/6 + 1/3,   0.0],   # nodo a
                  [1.0,   0.0,               0.0]])  # fuente: vs = 12
    # fmt: on
    b = np.array([0.0, 0.0, 12.0])
    vs, va, i_v = linalg.solve(A, b)
    vo = va
    io = vo / 3
    potencias = [
        (vs - va) ** 2 / 4,  # R 4 Ω
        va**2 / 6,  # R 6 Ω
        va**2 / 3,  # R 3 Ω
        vs * i_v,  # fuente de 12 V
    ]
    suma = round(sum(potencias), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    # Reducción del libro: 6 ∥ 3, divisor de tensión entre 4 Ω y 2 Ω, divisor de corriente entre 6 Ω y 3 Ω.
    r_par = 6 * 3 / (6 + 3)
    i_red = 12 / (4 + r_par)
    return {
        'vo [V]': vo,
        'io [A]': io,
        'p3 [W]': potencias[2],
        'vo por reducción [V]': r_par / (r_par + 4) * 12,
        'io por reducción [A]': 6 / (6 + 3) * i_red,
        'suma de potencias absorbidas [W]': suma,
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

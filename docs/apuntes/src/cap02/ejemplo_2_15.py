"""Ejemplo 2.15 (Alexander y Sadiku, 3.ª ed., sección 2.7): transformación estrella-delta.

Circuito de la figura 2.52: fuente de 120 V entre los terminales a (+) y b (referencia), y la red de resistores
a-c 12.5 Ω, a-n 10 Ω, c-n 5 Ω, c-b 15 Ω, n-b 20 Ω y a-b 30 Ω, que no se reduce sólo con serie y paralelo.

Planteo MNA de la red completa: incógnitas va, vc, vn y la corriente iV por la fuente (de + a −, por dentro), así
que i = −iV y Rab = 120/i. La transformación del libro (la estrella de 10, 20 y 5 Ω en n pasa a delta) se calcula
aparte y se imprime junto al resultado del MNA: las dos coinciden. La suma de las potencias absorbidas es cero.

Respuesta del libro: Rab = 9.632 Ω, i = 12.458 A (con la comprobación delta-estrella, 9.631 Ω y 12.46 A).
"""

import sys

import numpy as np
from scipy import linalg


def paralelo(r1, r2):
    """Resistencia equivalente de dos resistores en paralelo."""
    return r1 * r2 / (r1 + r2)


def resolver():
    """Plantea el sistema MNA A·x = b, lo resuelve, aplica la transformación del libro y devuelve las magnitudes."""
    # fmt: off
    #              va                        vc                     vn                   iV
    A = np.array([[1/12.5 + 1/10 + 1/30,    -1/12.5,               -1/10,               1.0],   # nodo a
                  [-1/12.5,                  1/12.5 + 1/5 + 1/15,  -1/5,                0.0],   # nodo c
                  [-1/10,                   -1/5,                   1/10 + 1/5 + 1/20,  0.0],   # nodo n
                  [1.0,                      0.0,                   0.0,                0.0]])  # fuente: va = 120
    # fmt: on
    b = np.array([0.0, 0.0, 0.0, 120.0])
    va, vc, vn, i_v = linalg.solve(A, b)
    i = -i_v
    potencias = [
        (va - vc) ** 2 / 12.5,  # R a-c
        (va - vn) ** 2 / 10,  # R a-n
        (vc - vn) ** 2 / 5,  # R c-n
        vc**2 / 15,  # R c-b
        vn**2 / 20,  # R n-b
        va**2 / 30,  # R a-b
        va * i_v,  # fuente de 120 V
    ]
    suma = round(sum(potencias), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    # Estrella en n (10 Ω a a, 20 Ω a b, 5 Ω a c) → delta: cada lado = (suma de productos) / (rama opuesta).
    productos = 10 * 20 + 20 * 5 + 5 * 10
    r_ab, r_ac, r_cb = productos / 5, productos / 20, productos / 10  # 70, 17.5 y 35 Ω
    r_eq = paralelo(paralelo(12.5, r_ac) + paralelo(15, r_cb), paralelo(30, r_ab))
    return {
        'R_ab [Ω]': 120 / i,
        'i [A]': i,
        'R_ab por estrella-delta [Ω]': r_eq,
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

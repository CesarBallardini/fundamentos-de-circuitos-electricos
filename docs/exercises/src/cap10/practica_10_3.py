"""Problema de práctica 10.3 (Alexander y Sadiku, 3.ª ed., sección 10.3): análisis de lazo en ca.

Circuito de la figura 10.8 (dado con impedancias), con tres lazos en sentido horario: lazo 1 (8 Ω, −j2 Ω y j4 Ω),
lazo 2 (j4 Ω, 6 Ω y la fuente de 10∠30° V, con su + arriba) y lazo 3 (la fuente de 2∠0° A y el 6 Ω). La fuente
de corriente empuja de derecha a izquierda, contra el sentido del lazo 3: I3 = −2 A.

Io es la corriente que baja por el resistor de 8 Ω: Io = −I1.

Respuesta del libro: Io = 1.194∠65.45° A.
"""

import sys

import numpy as np
from scipy import linalg


def fasor(z):
    """Texto 'módulo∠ángulo°' de un número complejo."""
    return f'{abs(z):.4f}∠{np.degrees(np.angle(z)):.2f}°'


def resolver():
    """Arma el sistema de lazos Z·I = V, lo resuelve y calcula la potencia compleja absorbida por cada elemento."""
    e = 10 * np.exp(1j * np.radians(30))
    # fmt: off
    #              I1       I2       I3
    Z = np.array([[8 + 2j, -4j,      0],    # lazo 1: (8 − j2 + j4)I1 − j4·I2 = 0
                  [-4j,     6 + 4j, -6],    # lazo 2: −j4·I1 + (6 + j4)I2 − 6·I3 = −10∠30°
                  [0,       0,       1]],   # lazo 3: I3 = −2 (fuente de corriente)
                 dtype=complex)
    # fmt: on
    v = np.array([0, -e, -2], dtype=complex)
    i1, i2, i3 = linalg.solve(Z, v)
    v_m = 4j * (i1 - i2)  # nodo entre −j2 Ω, j4 Ω y 6 Ω (tierra abajo)
    v_r = e  # nodo del terminal + de la fuente de tensión
    potencias = {
        '8 Ω': 0.5 * 8 * abs(i1) ** 2,
        '−j2 Ω': 0.5 * (-2j) * abs(i1) ** 2,
        'j4 Ω': 0.5 * 4j * abs(i1 - i2) ** 2,
        '6 Ω': 0.5 * 6 * abs(i2 - i3) ** 2,
        'V 10∠30°': 0.5 * v_r * np.conj(i2),  # I2 baja por la fuente: entra por su +
        'I 2∠0°': 0.5 * (v_r - v_m) * np.conj(2),  # la corriente va del nodo R al nodo M por dentro
    }
    return {'Z': Z, 'V': v, 'I1': i1, 'I2': i2, 'I3': i3, 'Io': -i1, 'potencias': potencias}


def main():
    """Imprime las corrientes de lazo, Io y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    for k in ('I1', 'I2', 'I3', 'Io'):
        print(f'{k} = {fasor(r[k])} A')
    for nombre, s in r['potencias'].items():
        print(f'  S({nombre}) = {s.real:9.4f} {s.imag:+9.4f}j VA')
    print(f'Suma de potencias complejas absorbidas: {abs(sum(r["potencias"].values())):.2e} VA')


if __name__ == '__main__':
    main()

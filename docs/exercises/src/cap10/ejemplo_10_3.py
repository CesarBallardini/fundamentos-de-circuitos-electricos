"""Ejemplo 10.3 (Alexander y Sadiku, 3.ª ed., sección 10.3): análisis de lazo en ca.

Circuito de la figura 10.7 (dado con impedancias), con tres lazos en sentido horario: lazo 1 (8 Ω, j10 Ω y el −j2 Ω
inferior), lazo 2 (los dos −j2 Ω, 4 Ω y la fuente de 20∠90° V) y lazo 3 (fuente de 5∠0° A, −j2 Ω superior y
j10 Ω). La fuente de corriente sólo pertenece al lazo 3, así que I3 = 5 A.

Planteo: las ecuaciones (10.3.1) y (10.3.2) del libro y la del lazo 3, en forma matricial Z·I = V.
Io es la corriente que sube por la fuente de 20∠90° V: Io = −I2.

Respuesta del libro: Io = 6.12∠144.78° A.
"""

import sys

import numpy as np
from scipy import linalg


def fasor(z):
    """Texto 'módulo∠ángulo°' de un número complejo."""
    return f'{abs(z):.4f}∠{np.degrees(np.angle(z)):.2f}°'


def resolver():
    """Arma el sistema de lazo Z·I = V, lo resuelve y calcula la potencia compleja absorbida por cada elemento."""
    e = 20j  # 20∠90° V
    # fmt: off
    #              I1        I2       I3
    Z = np.array([[8 + 8j,   2j,     -10j],   # lazo 1: (8 + j10 − j2)I1 + j2·I2 − j10·I3 = 0
                  [2j,       4 - 4j,  2j],    # lazo 2: j2·I1 + (4 − j4)I2 + j2·I3 = −20∠90°
                  [0,        0,       1]],    # lazo 3: I3 = 5 (fuente de corriente)
                 dtype=complex)
    # fmt: on
    v = np.array([0, -e, 5], dtype=complex)
    i1, i2, i3 = linalg.solve(Z, v)
    # Tensiones de nodo (tierra abajo) para la potencia de la fuente de corriente: E, entre los dos −j2 Ω;
    # A, arriba a la izquierda (terminal superior de la fuente de 5 A); B, entre la fuente de 5 A y el 8 Ω.
    v_e = -2j * (i1 - i2)
    v_a = v_e + (-2j) * (i3 - i2)
    v_b = v_e + 10j * (i1 - i3)
    potencias = {
        '8 Ω': 0.5 * 8 * abs(i1) ** 2,
        'j10 Ω': 0.5 * 10j * abs(i1 - i3) ** 2,
        '−j2 Ω (inferior)': 0.5 * (-2j) * abs(i1 - i2) ** 2,
        '−j2 Ω (superior)': 0.5 * (-2j) * abs(i3 - i2) ** 2,
        '4 Ω': 0.5 * 4 * abs(i2) ** 2,
        'V 20∠90°': 0.5 * e * np.conj(i2),  # I2 entra por el terminal +
        'I 5∠0°': 0.5 * (v_b - v_a) * np.conj(5),  # la corriente va de B a A por dentro de la fuente
    }
    return {'Z': Z, 'V': v, 'I1': i1, 'I2': i2, 'I3': i3, 'Io': -i2, 'potencias': potencias}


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

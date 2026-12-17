"""Problema de práctica 10.4 (Alexander y Sadiku, 3.ª ed., sección 10.3): superlazo en ca.

Circuito de la figura 10.11 (dado con impedancias): fuente de 50∠0° V, 10 Ω hasta el vértice superior T de un
puente con −j4 Ω (T a L), j8 Ω (T a R), 5 Ω (L a B) y −j6 Ω (R a B), con B unido al terminal − de la fuente y una
fuente de 2∠0° A de L a R. Lazos en sentido horario: lazo 1 (fuente, 10 Ω, −j4 Ω, 5 Ω), lazo 2 (triángulo
superior: j8 Ω, fuente de corriente, −j4 Ω) y lazo 3 (triángulo inferior: fuente de corriente, −j6 Ω, 5 Ω).
La fuente de corriente queda entre los lazos 2 y 3: superlazo, con I3 − I2 = 2.

Io es la corriente del resistor de 10 Ω: Io = I1.

Respuesta del libro: Io = 5.075∠5.943° A.
"""

import sys

import numpy as np
from scipy import linalg


def fasor(z):
    """Texto 'módulo∠ángulo°' de un número complejo."""
    return f'{abs(z):.4f}∠{np.degrees(np.angle(z)):.2f}°'


def resolver():
    """Plantea el sistema de lazos Z·I = V, lo resuelve y calcula la potencia compleja absorbida por cada elemento."""
    # fmt: off
    #              I1        I2     I3
    Z = np.array([[15 - 4j,  4j,   -5],        # lazo 1: 10·I1 − j4(I1 − I2) + 5(I1 − I3) = 50
                  [-5 + 4j,  4j,    5 - 6j],   # superlazo:j8·I2 − j6·I3 + 5(I3 − I1) − j4(I2 − I1) = 0
                  [0,       -1,     1]],       # fuente de 2 A: I3 − I2 = 2
                 dtype=complex)
    # fmt: on
    v = np.array([50, 0, 2], dtype=complex)
    i1, i2, i3 = linalg.solve(Z, v)
    v_t = 50 - 10 * i1
    v_l = v_t - (-4j) * (i1 - i2)
    v_r = v_t - 8j * i2
    potencias = {
        '10 Ω': 0.5 * 10 * abs(i1) ** 2,
        '−j4 Ω': 0.5 * (-4j) * abs(i1 - i2) ** 2,
        '5 Ω': 0.5 * 5 * abs(i1 - i3) ** 2,
        'j8 Ω': 0.5 * 8j * abs(i2) ** 2,
        '−j6 Ω': 0.5 * (-6j) * abs(i3) ** 2,
        'V 50∠0°': 0.5 * 50 * np.conj(-i1),  # I1 sale por el terminal +
        'I 2∠0°': 0.5 * (v_l - v_r) * np.conj(2),  # de L a R por dentro de la fuente
    }
    return {'Z': Z, 'V': v, 'I1': i1, 'I2': i2, 'I3': i3, 'Io': i1, 'V_L': v_l, 'V_R': v_r, 'potencias': potencias}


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

"""Ejemplo 10.4 (Alexander y Sadiku, 3.ª ed., sección 10.3): superlazo en ca.

Circuito de las figuras 10.9 y 10.10 (dado con impedancias), con cuatro lazos en sentido horario: lazo 1 (fuente de
10∠0° V, 8 Ω y −j2 Ω), lazo 2 (−j2 Ω, j5 Ω y la fuente de 3∠0° A, así que I2 = −3 A), lazo 3 (−j4 Ω, 8 Ω y la
fuente de 4∠0° A) y lazo 4 (fuente de 4∠0° A, 6 Ω y j5 Ω). Los lazos 3 y 4 forman un superlazo: I4 = I3 + 4.

Planteo: el sistema (10.4.7a) del libro, A·I = B. Vo es la tensión del capacitor de −j2 Ω: Vo = −j2(I1 − I2).

Respuesta del libro: Vo = 9.756∠222.32° V (−7.2134 − j6.568 V).
"""

import sys

import numpy as np
from scipy import linalg


def fasor(z):
    """Texto 'módulo∠ángulo°' de un número complejo."""
    return f'{abs(z):.4f}∠{np.degrees(np.angle(z)):.2f}°'


def resolver():
    """Arma el sistema (10.4.7a), lo resuelve y calcula la potencia compleja absorbida por cada elemento."""
    # fmt: off
    #              I1       I2    I3       I4
    A = np.array([[8 - 2j,  2j,  -8,       0],        # lazo 1
                  [0,       1,    0,       0],        # lazo 2: I2 = −3
                  [-8,     -5j,   8 - 4j,  6 + 5j],   # superlazo 3-4
                  [0,       0,   -1,       1]],       # fuente de 4 A: I4 − I3 = 4
                 dtype=complex)
    # fmt: on
    b = np.array([10, -3, 0, 4], dtype=complex)
    i1, i2, i3, i4 = linalg.solve(A, b)
    vo = -2j * (i1 - i2)
    # Tensiones de nodo (tierra abajo): ML entre la fuente de 10 V y el 8 Ω; MM = Vo; MR entre j5 Ω, 6 Ω y la fuente
    # de 3 A; T, el nodo superior (−j4 Ω, fuente de 4 A y 6 Ω).
    v_ml = 10
    v_mm = vo
    v_mr = v_mm - 5j * (i2 - i4)
    v_t = v_ml + 4j * i3
    potencias = {
        '−j4 Ω': 0.5 * (-4j) * abs(i3) ** 2,
        '8 Ω': 0.5 * 8 * abs(i1 - i3) ** 2,
        '−j2 Ω': 0.5 * (-2j) * abs(i1 - i2) ** 2,
        'j5 Ω': 0.5 * 5j * abs(i2 - i4) ** 2,
        '6 Ω': 0.5 * 6 * abs(i4) ** 2,
        'V 10∠0°': 0.5 * v_ml * np.conj(-i1),  # I1 sale por el terminal +
        'I 4∠0°': 0.5 * (v_mm - v_t) * np.conj(4),  # de MM a T por dentro de la fuente
        'I 3∠0°': 0.5 * (0 - v_mr) * np.conj(3),  # de tierra a MR por dentro de la fuente
    }
    return {'A': A, 'b': b, 'I': np.array([i1, i2, i3, i4]), 'Vo': vo, 'V_MR': v_mr, 'V_T': v_t,
            'potencias': potencias}  # fmt: skip


def main():
    """Imprime las corrientes de lazo, Vo y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    for k, i in enumerate(r['I'], 1):
        print(f'I{k} = {fasor(i)} A')
    print(f'Vo = {fasor(r["Vo"])} V = {r["Vo"].real:.4f} {r["Vo"].imag:+.4f}j V')
    for nombre, s in r['potencias'].items():
        print(f'  S({nombre}) = {s.real:9.4f} {s.imag:+9.4f}j VA')
    print(f'Suma de potencias complejas absorbidas: {abs(sum(r["potencias"].values())):.2e} VA')


if __name__ == '__main__':
    main()

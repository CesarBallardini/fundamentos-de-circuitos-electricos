"""Ejemplo 2.13 (Alexander y Sadiku, 3.ª ed., sección 2.6): divisor de corriente y balance de potencia.

Circuito de la figura 2.44a: fuente de 30 mA que empuja hacia el nodo t, resistor de 9 kΩ de t a la referencia
(tensión vo, corriente i1) y la rama serie de 6 kΩ (de t a m) y 12 kΩ (de m a la referencia), con corriente i2.

Planteo nodal: incógnitas vt y vm, en unidades del SI (siemens, amperes y volts). La reducción del libro
(6 + 12 = 18 kΩ y divisor de corriente entre 9 kΩ y 18 kΩ) se calcula aparte, en 'reduccion'.

Respuesta del libro: vo = 180 V; la fuente entrega 5.4 W; los resistores de 12 kΩ, 6 kΩ y 9 kΩ absorben 1.2 W,
0.6 W y 3.6 W.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema nodal A·x = b, lo resuelve y lo compara con el divisor de corriente."""
    # fmt: off
    #              vt                vm
    A = np.array([[1/9e3 + 1/6e3,  -1/6e3],           # nodo t: (sale por 9k y 6k) = 30 mA
                  [-1/6e3,          1/6e3 + 1/12e3]])  # nodo m
    # fmt: on
    b = np.array([30e-3, 0.0])
    vt, vm = linalg.solve(A, b)
    i1 = vt / 9e3
    i2 = (vt - vm) / 6e3
    potencias = {
        'R 9 kΩ': vt**2 / 9e3,
        'R 6 kΩ': (vt - vm) ** 2 / 6e3,
        'R 12 kΩ': vm**2 / 12e3,
        'I 30 mA': vt * (-30e-3),  # empuja la corriente hacia t: sale por el terminal de arriba
    }
    # Reducción del libro: 6 kΩ + 12 kΩ = 18 kΩ y divisor de corriente con el de 9 kΩ.
    r_serie = 6e3 + 12e3
    reduccion = {'i1': r_serie / (9e3 + r_serie) * 30e-3, 'i2': 9e3 / (9e3 + r_serie) * 30e-3}
    return {
        'A': A,
        'b': b,
        'vo': vt,
        'vm': vm,
        'i1': i1,
        'i2': i2,
        'p_fuente': -potencias['I 30 mA'],  # potencia que entrega la fuente
        'p9k': potencias['R 9 kΩ'],
        'p6k': potencias['R 6 kΩ'],
        'p12k': potencias['R 12 kΩ'],
        'potencias': potencias,
        'reduccion': reduccion,
    }


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=6, suppress=True)
    print('Matriz nodal A (S):\n', r['A'])
    print('Vector b (A):', r['b'])
    print(f'vo = {r["vo"]:.4f} V')
    print(f'i1 = {r["i1"] * 1e3:.4f} mA, i2 = {r["i2"] * 1e3:.4f} mA')
    print(f'Potencia que entrega la fuente: {r["p_fuente"]:.4f} W')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()

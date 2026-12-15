"""Ejemplo 2.13 (Alexander y Sadiku, 3.ª ed., sección 2.6): divisor de corriente y balance de potencia.

Circuito de la figura 2.44a: fuente de 30 mA que empuja hacia el nodo t, resistor de 9 kΩ de t a la referencia
(tensión vo, corriente i1) y la rama serie de 6 kΩ (de t a m) y 12 kΩ (de m a la referencia), con corriente i2.

Planteo nodal: incógnitas vt y vm, en unidades del SI (siemens, amperes y volts). La reducción del libro
(6 + 12 = 18 kΩ y divisor de corriente entre 9 kΩ y 18 kΩ) se calcula aparte y se imprime junto al resultado
nodal: las dos dan lo mismo. La suma de las potencias absorbidas es cero.

Respuesta del libro: vo = 180 V; la fuente entrega 5.4 W; los resistores de 12 kΩ, 6 kΩ y 9 kΩ absorben 1.2 W,
0.6 W y 3.6 W.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema nodal A·x = b, lo resuelve, aplica el divisor de corriente y devuelve las magnitudes."""
    # fmt: off
    #              vt                vm
    A = np.array([[1/9e3 + 1/6e3,  -1/6e3],           # nodo t: (sale por 9k y 6k) = 30 mA
                  [-1/6e3,          1/6e3 + 1/12e3]])  # nodo m
    # fmt: on
    b = np.array([30e-3, 0.0])
    vt, vm = linalg.solve(A, b)
    i1 = vt / 9e3
    i2 = (vt - vm) / 6e3
    p9k = vt**2 / 9e3
    p6k = (vt - vm) ** 2 / 6e3
    p12k = vm**2 / 12e3
    p_fuente = vt * 30e-3  # potencia que entrega la fuente (empuja la corriente hacia t)
    suma = round(p9k + p6k + p12k - p_fuente, 9) + 0.0  # absorbidas; sin el ruido de redondeo (ni −0)
    # Reducción del libro: 6 kΩ + 12 kΩ = 18 kΩ y divisor de corriente con el de 9 kΩ.
    r_serie = 6e3 + 12e3
    return {
        'vo [V]': vt,
        'i1 [mA]': i1 * 1e3,
        'i2 [mA]': i2 * 1e3,
        'i1 por divisor [mA]': r_serie / (9e3 + r_serie) * 30,
        'i2 por divisor [mA]': 9e3 / (9e3 + r_serie) * 30,
        'p fuente [W]': p_fuente,
        'p9k [W]': p9k,
        'p6k [W]': p6k,
        'p12k [W]': p12k,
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

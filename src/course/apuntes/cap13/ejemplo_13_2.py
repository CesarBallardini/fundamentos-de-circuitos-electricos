"""Ejemplo 13.2 (Alexander y Sadiku, 3.ª ed., sección 13.2, p. 562): una corriente de lazo que recorre las dos bobinas.

Figura 13.11: fuente de 100∠0° V, 4 Ω y −j3 Ω hasta el nodo central; de allí baja la bobina de j6 Ω (punto
arriba) y sale a la derecha la de j8 Ω (punto a la derecha), seguida de 5 Ω; mutua j2 Ω. Ecuaciones de lazo
(13.2.1) y (13.2.2): (4 + j3)I1 − j8I2 = 100 y −j8I1 + (5 + j18)I2 = 0.

Respuesta del libro: I1 = 20.3∠3.5° A, I2 = 8.693∠19° A.
"""

import sys

import numpy as np


def texto(valor):
    """Cómo se imprime un valor: un complejo como a+bj, sin residuos de redondeo; una lista, separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(x) for x in valor)
    if isinstance(valor, complex):
        tope = 1e-9 * abs(valor)
        valor = complex(*(0.0 if abs(x) <= tope else x for x in (valor.real, valor.imag)))
    return f'{valor:.6g}'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    # fmt: off
    Z = np.array([[4 + 3j, -8j],        # (13.2.1)
                  [-8j,    5 + 18j]])   # (13.2.2): j6 + j8 de las bobinas y 2·j2 de las mutuas
    # fmt: on
    I1, I2 = np.linalg.solve(Z, np.array([100, 0]))
    return {'I1 [A]': I1, 'I2 [A]': I2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

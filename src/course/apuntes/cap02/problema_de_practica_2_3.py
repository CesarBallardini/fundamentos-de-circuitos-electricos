"""Problema de práctica 2.3 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 35): i y R a partir de la potencia.

Un resistor conectado a una fuente v = 10 cos t V absorbe p = 20 cos² t mW. En cada instante i = p/v y R = v/i; el
programa evalúa los cocientes en varios instantes (donde cos t no se anula) y comprueba que la amplitud de i y el
valor de R no dependen del instante elegido.

Respuesta del libro: i = 2 cos t mA, R = 5 kΩ.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    t = np.array([0.0, 0.4, 1.0, 2.5, 4.0])  # s, instantes con cos t ≠ 0
    v = 10 * np.cos(t)  # V
    p = 20e-3 * np.cos(t) ** 2  # W
    i = p / v  # A
    amplitud = i / np.cos(t)  # A: el factor que multiplica a cos t
    r = v / i  # Ω
    if not (np.allclose(amplitud, amplitud[0]) and np.allclose(r, r[0])):
        raise ValueError('la amplitud de i y R tendrían que ser las mismas en todos los instantes')
    return {'amplitud de i [mA]': amplitud[0] * 1e3, 'R [kΩ]': r[0] / 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

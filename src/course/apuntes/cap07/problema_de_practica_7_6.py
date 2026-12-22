"""Problema de práctica 7.6 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 270): un pulso doble y su integral.

Figura 7.33: i(t) vale 10 entre 0 y 2, −10 entre 2 y 4, y cero fuera de ese intervalo.

Planteo: cada salto es un escalón de la altura del salto; la integral de un escalón es una rampa, de modo que
i = 10[u(t) − 2u(t − 2) + u(t − 4)] y q(t) = ∫ i dt = 10[r(t) − 2r(t − 2) + r(t − 4)].

Respuesta del libro: 10[u(t) − 2u(t − 2) + u(t − 4)], 10[r(t) − 2r(t − 2) + r(t − 4)] (figura 7.34).
"""

import sys

import numpy as np


def u(t):
    """Escalón unitario."""
    return np.where(t > 0, 1.0, 0.0)


def r(t):
    """Rampa unitaria."""
    return t * u(t)


def i(t):
    """El pulso, con escalones."""
    return 10.0 * (u(t) - 2.0 * u(t - 2.0) + u(t - 4.0))


def q(t):
    """Su integral desde −∞, con rampas."""
    return 10.0 * (r(t) - 2.0 * r(t - 2.0) + r(t - 4.0))


def resolver():
    """Valores del pulso y de su integral, con la unidad en la clave."""
    resultado = {f'i({t:g}) [A]': float(i(np.array(t))) for t in (1.0, 3.0, 5.0)}
    resultado |= {f'q({t:g}) [C]': float(q(np.array(t))) for t in (1.0, 2.0, 3.0, 4.0, 6.0)}
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

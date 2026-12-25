"""Problema de práctica 14.6 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 629): H(s) leída de un diagrama de Bode.

Figura 14.20: la magnitud vale 0 dB hasta ω = 0.5, sube con +20 dB/década hasta ω = 1, queda plana hasta 10 y baja
con −40 dB/década después. La recta inicial de 0 dB es la constante K = 1; el quiebre hacia arriba en 0.5 es un
cero simple, el de 1 un polo simple que anula esa pendiente, y el de 10 un polo doble. Así
H = (1 + s/0.5)/((1 + s)(1 + s/10)²) = 200(s + 0.5)/((s + 1)(s + 10)²): el coeficiente del numerador es
K·1·10²/0.5. La meseta está 20 log(1/0.5) = 6.02 dB arriba de la recta inicial.

Respuesta del libro: H(s) = 200(s + 0.5)/((s + 1)(s + 10)²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    K = 10 ** (0 / 20)  # la recta inicial está en 0 dB
    cero = 0.5
    polos = [1.0, 10.0, 10.0]
    h = 200 * (3j + 0.5) / ((3j + 1) * (3j + 10) ** 2)  # en ω = 3 rad/s, en la meseta
    return {
        'K': K,
        'cero [rad/s]': cero,
        'polos [rad/s]': polos,
        'coeficiente del numerador': K * math.prod(polos) / cero,
        'nivel de la meseta [dB]': 20 * math.log10(1 / cero),
        'HdB exacta en ω = 3 [dB]': 20 * math.log10(abs(h)),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()

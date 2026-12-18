"""Ejemplo 14.6 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 628): H(s) leída de un diagrama de Bode.

Figura 14.19: la magnitud sube con +20 dB/década hasta 40 dB en ω = 1, queda plana hasta 5, baja con
−20 dB/década hasta 20 y con −40 dB/década después. La pendiente inicial es un cero en el origen; cada quiebre
hacia abajo, en 1, 5 y 20 rad/s, un polo simple. La recta inicial 20·log10(Kω) vale 40 dB en ω = 1, así que
K = 10^(40/20) = 100, y H = 100jω/((1 + jω)(1 + jω/5)(1 + jω/20)) = 10⁴s/((s + 1)(s + 5)(s + 20)): el coeficiente
del numerador es K·1·5·20.

Respuesta del libro: H(s) = 10⁴s/((s + 1)(s + 5)(s + 20)).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    K = 10 ** (40 / 20)  # la recta de +20 dB/década pasa por 40 dB en ω = 1
    polos = [1.0, 5.0, 20.0]  # cada quiebre hacia abajo, −20 dB/década
    return {
        'K': K,
        'esquinas [rad/s]': polos,
        'coeficiente del numerador': K * math.prod(polos),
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

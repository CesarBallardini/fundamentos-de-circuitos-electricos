"""Ejemplo 14.3 (Alexander y Sadiku, 3.ª ed., sección 14.4, pp. 624–625): diagrama de Bode con dos esquinas.

H(ω) = 200jω/((jω + 2)(jω + 10)). Sacando factor común 2 y 10 de los paréntesis queda la forma estándar
H = 10jω/((1 + jω/2)(1 + jω/10)): K = 200/(2·10) = 10, un cero en el origen (+20 dB/década desde el comienzo) y
dos polos simples, con esquinas en 2 y 10 rad/s, que restan 20 dB/década cada uno. La fase parte de 90° (el cero
en el origen) y cada polo le quita 90°.

Respuesta del libro: H = 10jω/((1 + jω/2)(1 + jω/10)); esquinas en 2 y 10 rad/s; pendientes de +20, 0 y
−20 dB/década; la fase va de 90° a −90°.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    polos = [2.0, 10.0]
    K = 200 / math.prod(polos)
    pendientes = [20.0]  # el cero en el origen
    for _ in polos:
        pendientes.append(pendientes[-1] - 20)
    return {
        'K': K,
        'esquinas [rad/s]': sorted(polos),
        'pendientes de la asíntota [dB/década]': pendientes,
        'fase en ω → 0 y en ω → ∞ [°]': [90.0, 90.0 - 90 * len(polos)],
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

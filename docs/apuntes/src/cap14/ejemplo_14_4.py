"""Ejemplo 14.4 (Alexander y Sadiku, 3.ª ed., sección 14.4, pp. 625–626): diagrama de Bode con un polo doble.

H(ω) = (jω + 10)/(jω(jω + 5)²). Forma estándar: H = 0.4(1 + jω/10)/(jω(1 + jω/5)²), con K = 10/5² = 0.4. El
polo en el origen da −20 dB/década desde el comienzo; el polo doble en 5 resta 40 dB/década y el cero en 10 suma
20. La fase parte de −90° (el polo en el origen); el cero suma 90° y el polo doble resta 180°.

Respuesta del libro: K = 0.4; esquinas en 5 y 10 rad/s; pendientes de −20, −60 y −40 dB/década; la fase va de
−90° a −180°.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    cero, polo_doble = 10.0, 5.0
    K = cero / polo_doble**2
    return {
        'K': K,
        'esquinas [rad/s]': [polo_doble, cero],
        'pendientes de la asíntota [dB/década]': [-20.0, -20.0 - 40, -20.0 - 40 + 20],
        'fase en ω → 0 y en ω → ∞ [°]': [-90.0, -90.0 + 90 - 180],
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

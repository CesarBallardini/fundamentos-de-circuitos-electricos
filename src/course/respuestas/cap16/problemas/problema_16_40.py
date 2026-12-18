"""Problema 16.40 (Alexander y Sadiku, 3.ª ed., sección 16.4): respuestas al impulso y al escalón de un RL.

La fuente alimenta un inductor L en serie con un resistor R, y la salida es la tensión del resistor. Divisor de
tensión: H = R/(R + sL) = (R/L)/(s + R/L).
a) h(t) = L⁻¹{H} = (R/L)e^(−Rt/L).
b) La respuesta al escalón es la inversa de H/s = 1/s − 1/(s + R/L): y(t) = 1 − e^(−Rt/L).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(s)': r'$\frac{R}{R + sL}$',
        'a) h(t) [1/s]': r'$\frac{R}{L}e^{-Rt/L}$',
        'b) y(t)': '$1 - e^{-Rt/L}$',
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

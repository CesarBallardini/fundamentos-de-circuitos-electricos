"""Problema 14.56 (Alexander y Sadiku, 3.ª ed., sección 14.7): pasabanda y rechazabanda de un RLC en serie.

a) Con la salida en R: H = R/(R + sL + 1/sC) = s(R/L)/(s² + sR/L + 1/LC) = sB/(s² + sB + ω0²), con B = R/L y
ω0² = 1/LC. b) Con la salida en la rama LC: H = (sL + 1/sC)/(R + sL + 1/sC) = (s² + ω0²)/(s² + sB + ω0²).
Las dos respuestas son expresiones y se escriben como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) H(s)': r'$\frac{sB}{s^{2} + sB + \omega_0^{2}}$',
        'b) H(s)': r'$\frac{s^{2} + \omega_0^{2}}{s^{2} + sB + \omega_0^{2}}$',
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

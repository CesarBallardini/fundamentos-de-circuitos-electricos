"""Problema 14.1 (Alexander y Sadiku, 3.ª ed., sección 14.2): pasaaltas RC con la salida en R.

La fuente vi alimenta un capacitor C en serie y la salida es la tensión de la resistencia R, a tierra. Divisor de
tensión: H = R/(R + 1/jωC) = jωRC/(1 + jωRC), y con ω0 = 1/RC, H = (jω/ω0)/(1 + jω/ω0). Como polinomios en
x = jω/ω0, el numerador es x y el denominador 1 + x: H(0) es el cociente de los términos independientes y H(∞) el
de los coeficientes de x. La expresión se escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    num, den = [1.0, 0.0], [1.0, 1.0]  # en potencias decrecientes de x = jω/ω0
    return {
        'H(ω)': r'$\frac{j\omega/\omega_0}{1 + j\omega/\omega_0}$',
        'H(0)': num[-1] / den[-1],
        'H(∞)': num[0] / den[0],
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

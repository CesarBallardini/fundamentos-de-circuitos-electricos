"""Problema 16.53 (Alexander y Sadiku, 3.ª ed., sección 16.6): estabilidad de un RLC paralelo.

La fuente is alimenta R, C y L en paralelo, y la salida es la corriente io del inductor. Divisor de corriente:

    Io/Is = (1/(sL))/(1/R + sC + 1/(sL)) = (1/(LC))/(s² + s/(RC) + 1/(LC))

Los polos son −1/(2RC) ± √(1/(4R²C²) − 1/(LC)); con R, L y C positivos los dos coeficientes del denominador son
positivos y los polos quedan en el semiplano izquierdo: la red es estable.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(s)': r'$\frac{1/(LC)}{s^{2} + s/(RC) + 1/(LC)}$',
        'polos': r'$-\frac{1}{2RC} \pm \sqrt{\frac{1}{4R^{2}C^{2}} - \frac{1}{LC}}$',
        'condición': 'estable para R > 0 (con L > 0 y C > 0)',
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

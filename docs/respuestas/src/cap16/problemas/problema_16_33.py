"""Problema 16.33 (Alexander y Sadiku, 3.ª ed., sección 16.4): función de transferencia de una respuesta al escalón.

La respuesta al escalón dada es 4 + 0.5e^(−3t) − e^(−2t)(2cos 4t + 3sen 4t). Su transformada, con el seno
reescrito en términos de s + 2, es

    Y(s) = 4/s + 0.5/(s + 3) − (2s + 16)/(s² + 4s + 20)

y como la entrada es 1/s, H(s) = s·Y(s). Controles: H(∞) = y(0⁺) = 2.5 y H(0) = y(∞) = 4.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(s)': r'$\frac{2.5s^{3} + 8s^{2} + 90s + 240}{(s + 3)(s^{2} + 4s + 20)}$',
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

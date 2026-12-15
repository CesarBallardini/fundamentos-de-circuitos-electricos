"""Problema 6.1 (Alexander y Sadiku, 3.ª ed., sección 6.2): corriente y potencia de un capacitor.

Capacitor de 5 F con v = 2t·e^(−3t) V. Con la regla del producto, dv/dt = 2(1 − 3t)e^(−3t), así que
i = C dv/dt = 10(1 − 3t)e^(−3t) A, y p = v·i = 20t(1 − 3t)e^(−6t) W. Las respuestas son expresiones: el programa
calcula sus coeficientes y las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 5.0  # F
    a = C * 2  # coeficiente de i: C·2(1 − 3t)e^(−3t)
    b = 2 * a  # coeficiente de p = v·i: 2t·e^(−3t)·a(1 − 3t)e^(−3t)
    return {'i(t) [A]': f'${a:g}(1-3t)e^{{-3t}}$', 'p(t) [W]': f'${b:g}t(1-3t)e^{{-6t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

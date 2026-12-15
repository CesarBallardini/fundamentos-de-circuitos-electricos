"""Problema 6.86 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): tensión de un motor modelado con R y L.

Motor modelado por 12 Ω en serie con 200 mH, recorrido por i = 2t·e^(−10t) A. v = Ri + L di/dt =
24t·e^(−10t) + 0.2·2(1 − 10t)e^(−10t) = (0.4 + 20t)e^(−10t) V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L = 12.0, 0.2  # Ω, H
    a = L * 2  # V, término constante (de L di/dt)
    b = R * 2 - L * 2 * 10  # V/s, coeficiente de t
    return {'v(t) [V]': f'$({a:g}+{b:g}t)e^{{-10t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

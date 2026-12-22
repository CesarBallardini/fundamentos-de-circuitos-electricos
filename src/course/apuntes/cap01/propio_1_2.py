"""Ejemplo propio 1.2 (apuntes del capítulo 1, sección 1.5): una potencia que cambia de signo.

Por un elemento circula i = 2 sen πt A, que entra por su terminal +, con v = 5 cos πt V entre sus terminales. La
potencia absorbida es p = v·i, y la energía de un intervalo es su integral (aquí con scipy.integrate.quad).

Resultado de los apuntes: p(0.125 s) = 3.5355 W, p(0.75 s) = −5 W, w(0 a 0.5 s) = 5/π = 1.5915 J, w(0 a 1 s) = 0.
"""

import math
import sys

from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""

    def potencia(t):
        return 5 * math.cos(math.pi * t) * 2 * math.sin(math.pi * t)  # W: v·i

    w_medio, _ = quad(potencia, 0.0, 0.5)
    w_periodo, _ = quad(potencia, 0.0, 1.0)
    return {
        'p(0.125 s) [W]': potencia(0.125),
        'p(0.75 s) [W]': potencia(0.75),
        'w(0 a 0.5 s) [J]': w_medio,
        'w(0 a 1 s) [J]': round(w_periodo, 9) + 0.0,  # sin el ruido de redondeo (ni −0)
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

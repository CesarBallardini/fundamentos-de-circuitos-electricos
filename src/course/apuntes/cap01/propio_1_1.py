"""Ejemplo propio 1.1 (apuntes del capítulo 1, sección 1.3): de la carga a la corriente y de vuelta.

La carga que entra por un terminal es q(t) = 4(1 − e^(−5t)) mC para t ≥ 0. Su derivada es i = 20e^(−5t) mA; la carga
que entra entre 0 y 0.2 s se obtiene integrando esa corriente (aquí con scipy.integrate.quad, en forma numérica) y
se compara con q(0.2) − q(0). La cantidad de cargas elementales es Q/|e|.

Resultado de los apuntes: i(0) = 20 mA, i(0.2 s) = 7.3576 mA, Q = 2.5285 mC, n = 1.578×10¹⁶.
"""

import math
import sys

from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""

    def corriente(t):
        return 20 * math.exp(-5 * t)  # mA: dq/dt de q = 4(1 − e^(−5t)) mC

    q_mc, _ = quad(corriente, 0.0, 0.2)  # mA·s = mC
    return {
        'i(0) [mA]': corriente(0.0),
        'i(0.2 s) [mA]': corriente(0.2),
        'Q [mC]': q_mc,
        'n': q_mc * 1e-3 / 1.602e-19,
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

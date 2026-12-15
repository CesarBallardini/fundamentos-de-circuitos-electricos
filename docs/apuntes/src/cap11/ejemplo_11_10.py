"""Ejemplo 11.10 (Alexander y Sadiku, 3.ª ed., sección 11.5, p. 472): factor de potencia y potencia de una fuente.

Figura 11.18: la fuente de 30∠0° V rms alimenta un resistor de 6 Ω en serie con el paralelo de −j2 Ω y 4 Ω.
Z = 6 + 4 ∥ (−j2); fp = cos(∠Z), adelantado porque Z es capacitiva; Irms = 30/|Z| y P = Irms²·Re(Z).

Respuesta del libro: fp = 0.9734 adelantado, Irms = 4.286 A, P = 125 W (con |Z| redondeado a 7 Ω).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vrms = 30.0  # V
    Zp = 4 * -2j / (4 - 2j)  # 4 ∥ (−j2)
    Z = 6 + Zp
    Irms = Vrms / abs(Z)
    return {
        'fp': math.cos(cmath.phase(Z)),
        'fp es': 'adelantado' if Z.imag < 0 else 'atrasado',
        'Irms [A]': Irms,
        'P [W]': Irms**2 * Z.real,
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

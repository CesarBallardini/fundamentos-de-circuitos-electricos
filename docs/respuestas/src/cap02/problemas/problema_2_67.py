"""Problema 2.67 (Alexander y Sadiku, 3.ª ed., sección 2.8): el error de carga de un voltímetro.

Figura 2.127: la fuente de 2 mA alimenta 5 kΩ en paralelo con la rama 1 kΩ + 4 kΩ, sobre el que está Vo. Un
voltímetro de 6 kΩ, y luego uno de 36 kΩ, en paralelo con los 4 kΩ cambia Vo; el error es relativo al Vo sin
medidor. Divisor de corriente en cada caso.
"""

import math
import sys


def vo(r_medidor=math.inf):
    """Vo de la figura 2.127, en volts, con un medidor de r_medidor ohms sobre los 4 kΩ."""
    r4 = 4e3 if math.isinf(r_medidor) else 1.0 / (1.0 / 4e3 + 1.0 / r_medidor)
    i_rama = 2e-3 * 5e3 / (5e3 + 1e3 + r4)  # divisor de corriente
    return i_rama * r4


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v0, v6, v36 = vo(), vo(6e3), vo(36e3)
    return {
        'a) Vo [V]': v0,
        "b) Vo' [V]": v6,
        'c) error 6 kΩ [%]': abs(v0 - v6) / v0 * 100,
        'd) error 36 kΩ [%]': abs(v0 - v36) / v0 * 100,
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

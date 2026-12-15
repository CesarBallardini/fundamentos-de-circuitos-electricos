"""Problema 11.96 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): carga adaptada a un amplificador.

Un amplificador con impedancia de salida 40 + j8 Ω y 146 V (eficaces) en vacío, a 300 Hz. La carga adaptada es
ZL = 40 − j8 Ω: un capacitor de C = 1/(ω·8) en serie con 40 Ω; Pmáx = VTh²/(4RTh) con VTh eficaz.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ZTh, VTh = 40 + 8j, 146.0  # Ω, V rms
    return {
        'a) ZL [Ω]': ZTh.conjugate(),
        'a) C [F]': 1 / (2 * math.pi * 300 * ZTh.imag),
        'b) P [W]': VTh**2 / (4 * ZTh.real),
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

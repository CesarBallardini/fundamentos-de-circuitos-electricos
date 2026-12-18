"""Problema 11.77 (Alexander y Sadiku, 3.ª ed., sección 11.9): lectura de un wattímetro.

120 cos 2t V alimenta, por 6 Ω y 4 H en serie, la bobina de corriente; detrás, 0.1 F y 15 Ω en paralelo a
tierra, con la bobina de tensión sobre ellos. Fasores eficaces (120/√2 V, j8 Ω, −j5 Ω): el wattímetro mide la
potencia de 15 Ω ∥ −j5 Ω, Re(Vc I*).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 2.0  # rad/s
    Vs = 120 / math.sqrt(2)  # V rms
    Zc = 1 / (1j * omega * 0.1)
    Zp = 15 * Zc / (15 + Zc)
    I_linea = Vs / (6 + 1j * omega * 4 + Zp)
    Vc = I_linea * Zp
    return {'P wattímetro [W]': (Vc * I_linea.conjugate()).real}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

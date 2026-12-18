"""Problema 11.78 (Alexander y Sadiku, 3.ª ed., sección 11.9): lectura de un wattímetro.

20 cos 4t V alimenta, por 10 Ω, la bobina de corriente; detrás, 5 Ω y 1 H en serie hasta el nodo e, con 4 Ω
y 1/12 F a tierra; la bobina de tensión mide la tensión a la salida de la de corriente. Fasores eficaces (j4 Ω,
−j3 Ω): el wattímetro mide la potencia de Z = 5 + j4 + (4 ∥ −j3), Re(Vc I*).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 4.0  # rad/s
    Vs = 20 / math.sqrt(2)  # V rms
    Zc = 1 / (1j * omega / 12)
    Z = 5 + 1j * omega * 1 + 4 * Zc / (4 + Zc)
    I_linea = Vs / (10 + Z)
    Vc = I_linea * Z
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

"""Problema 11.95 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): máxima potencia en un altavoz.

Una fuente de 4.6 V rms con 10 Ω internos y un capacitor de acople de 40 nF alimenta un altavoz de 4 Ω y
80 mH. Las resistencias son fijas: P = Vs²·4/|14 + j(ωL − 1/ωC)|² es máxima cuando la reactancia se anula,
ω = 1/√(LC), y entonces P = Vs²·4/14².
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L, C, Vs = 80e-3, 40e-9, 4.6  # H, F, V rms
    omega = 1 / math.sqrt(L * C)
    return {'a) f [Hz]': omega / (2 * math.pi), 'b) P [W]': Vs**2 * 4 / (10 + 4) ** 2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

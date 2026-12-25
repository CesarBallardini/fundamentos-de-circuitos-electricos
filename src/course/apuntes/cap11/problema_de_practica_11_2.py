"""Problema de práctica 11.2 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 462): potencia en una impedancia.

Por la impedancia Z = 20∠−22° Ω circula I = 10∠30° A (fasor de pico). Sólo la parte resistiva absorbe potencia
promedio: P = ½|I|²R, con R = 20 cos(−22°) Ω. Comprobación: con V = ZI, ½VmIm cos(θv − θi) da lo mismo.

Respuesta del libro: P = 927.2 W.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Icarga = cmath.rect(10, math.radians(30))  # A, pico
    Z = cmath.rect(20, math.radians(-22))  # Ω
    V = Z * Icarga
    S = 0.5 * V * Icarga.conjugate()
    return {
        'P [W]': 0.5 * abs(Icarga) ** 2 * Z.real,
        'P con V e I [W]': 0.5 * abs(V) * abs(Icarga) * math.cos(cmath.phase(V) - cmath.phase(Icarga)),
        'Q [VAR]': S.imag,
        'V [V]': V,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 10.54 (Alexander y Sadiku, 3.ª ed., sección 10.5): el problema 10.7 por transformación de fuentes.

Es el circuito del problema 10.7 (figura 10.56). La fuente de 120∠−15° V con 40 + j20 Ω pasa a una
fuente de corriente en paralelo con 40 + j20 Ω; se le resta la de 6∠30° A que sale del nodo, y la corriente que
queda, por (40 + j20) ∥ (−j30) ∥ 50 Ω, da V.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Zs = 40 + 20j
    I_neta = cmath.rect(120, math.radians(-15)) / Zs - cmath.rect(6, math.radians(30))
    V = I_neta / (1 / Zs + 1 / (-30j) + 1 / 50)
    return {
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

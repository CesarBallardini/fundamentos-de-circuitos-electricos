"""Ejemplo 10.16 (Alexander y Sadiku, 3.ª ed., sección 10.9, p. 440): oscilador de Wien de 100 kHz.

El oscilador de la figura 10.42 con R1 = R2 = R y C1 = C2 = C: para fo = 100 kHz, RC = 1/(2π fo); con
R = 10 kΩ queda C, y para la ganancia 1 + Rf/Rg = 3 se eligen Rg = 10 kΩ y Rf = 2Rg. La red de Wien con esos valores
da a fo V2/Vo = 1/3, real.

Respuesta del libro: RC = 1.59 µs, C = 159 pF, Rf = 20 kΩ, Rg = 10 kΩ.
"""

import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    fo = 100e3  # Hz
    RC = 1 / (2 * math.pi * fo)
    R = 10e3
    C = RC / R
    Rg = 10.0  # kΩ
    Rf = 2 * Rg  # ganancia 1 + Rf/Rg = 3
    w = 2 * math.pi * fo
    Zs = R + 1 / (1j * w * C)  # R1 y C1 en serie
    Zp = par(R, 1 / (1j * w * C))  # R2 y C2 en paralelo
    V2 = (Zp / (Zs + Zp)).real  # en fo la parte imaginaria se anula
    return {
        'RC [µs]': RC * 1e6,
        'C [pF]': C * 1e12,
        'Rf [kΩ]': Rf,
        'Rg [kΩ]': Rg,
        'V2/Vo en fo': V2,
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

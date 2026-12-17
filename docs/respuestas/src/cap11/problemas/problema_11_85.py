"""Problema 11.85 (Alexander y Sadiku, 3.ª ed., sección 11.9): sistema monofásico de tres hilos.

Dos fuentes de 120∠0° V rms apiladas, con el neutro en el medio: la línea 1 está a +120 V y la 2 a −120 V
respecto del neutro, a 60 Hz. Una lámpara de 10 Ω va de la línea 1 al neutro, una heladera de 10 Ω + 15 mH del
neutro a la línea 2 y una estufa de 30 Ω entre las dos líneas. Las tensiones son fijas, así que cada corriente
se obtiene de la ley de Ohm. Las tres corrientes van con el sentido de las flechas (hacia las cargas), con
I1 + In + I2 = 0; S es lo que absorben las tres cargas.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V1, V2 = 120.0, -120.0  # V rms de cada línea respecto del neutro
    Z_lampara, Z_estufa = 10.0, 30.0
    Z_heladera = 10 + 1j * 2 * math.pi * 60 * 15e-3
    I_lampara = V1 / Z_lampara  # de la línea 1 al neutro
    I_heladera = (0 - V2) / Z_heladera  # del neutro a la línea 2
    I_estufa = (V1 - V2) / Z_estufa  # de la línea 1 a la línea 2
    I1 = complex(I_lampara + I_estufa)
    I2 = -(I_heladera + I_estufa)
    S = V1**2 / Z_lampara + V2**2 / Z_heladera.conjugate() + (V1 - V2) ** 2 / Z_estufa
    return {
        'a) I1 rms [A]': I1,
        'a) I2 rms [A]': I2,
        'a) In rms [A]': -(I1 + I2),
        'b) S [VA]': S,
        'c) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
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

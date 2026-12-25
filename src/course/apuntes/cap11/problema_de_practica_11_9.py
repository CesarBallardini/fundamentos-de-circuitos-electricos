"""Problema de práctica 11.9 (Alexander y Sadiku, 3.ª ed., sección 11.5, p. 472): fp y potencia aparente de una carga.

La carga Z = 60 + j40 Ω tiene aplicada v(t) = 150 cos(377t + 10°) V (amplitud). El fp es el coseno del ángulo de Z,
atrasado porque la carga es inductiva; S = VrmsIrms, con Irms = Vrms/|Z|. Comprobación: S = ½VI* con los fasores de
pico tiene módulo S y ángulo el de Z.

Respuesta del libro: fp = 0.832 atrasado, S = 156 VA.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = cmath.rect(150, math.radians(10))  # V, pico
    Z = 60 + 40j  # Ω
    Icarga = V / Z
    Vrms, Irms = abs(V) / math.sqrt(2), abs(Icarga) / math.sqrt(2)
    S = 0.5 * V * Icarga.conjugate()
    return {
        'fp': math.cos(cmath.phase(Z)),
        'fp es': 'atrasado' if Z.imag > 0 else 'adelantado',
        '|S| [VA]': Vrms * Irms,
        'S [VA]': S,
        '∠S [°]': math.degrees(cmath.phase(S)),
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

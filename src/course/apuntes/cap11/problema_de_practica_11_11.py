"""Problema de práctica 11.11 (Alexander y Sadiku, 3.ª ed., sección 11.6, p. 476): potencia compleja de una carga.

Fasores eficaces Vrms = 110∠85° V e Irms = 0.4∠15° A. S = Vrms Irms* = 44∠70° VA; P y Q son sus partes real e
imaginaria, fp = cos 70° (atrasado, Q > 0) y Z = Vrms/Irms. Comprobación: Irms² Z = S.

Respuesta del libro: S = 44∠70° VA, 44 VA; P = 15.05 W, Q = 41.35 VAR; fp = 0.342 atrasado, Z = 94.06 + j258.4 Ω.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = cmath.rect(110, math.radians(85))  # V rms
    Icarga = cmath.rect(0.4, math.radians(15))  # A rms
    S = V * Icarga.conjugate()
    Z = V / Icarga
    return {
        'S [VA]': S,
        '|S| [VA]': abs(S),
        '∠S [°]': math.degrees(cmath.phase(S)),
        'P [W]': S.real,
        'Q [VAR]': S.imag,
        'fp': math.cos(cmath.phase(S)),
        'fp es': 'atrasado' if S.imag > 0 else 'adelantado',
        'Z [Ω]': Z,
        'I² Z [VA]': abs(Icarga) ** 2 * Z,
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

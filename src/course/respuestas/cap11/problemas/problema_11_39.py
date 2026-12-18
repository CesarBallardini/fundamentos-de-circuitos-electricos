"""Problema 11.39 (Alexander y Sadiku, 3.ª ed., sección 11.5): factor de potencia de un motor y su corrección.

Un motor de 4.2 + j3.6 Ω a 220 V rms y 60 Hz. S = Vrms²/Z*; fp = P/|S|. Para fp unitario, un capacitor en
paralelo debe aportar Qc = Q: C = Q/(ωVrms²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vrms, omega = 220.0, 2 * math.pi * 60  # V, rad/s
    Z = 4.2 + 3.6j  # Ω
    S = Vrms**2 / Z.conjugate()
    return {
        'a) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
        'P [W]': S.real,
        'Q [VAR]': S.imag,
        'b) C [F]': S.imag / (omega * Vrms**2),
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

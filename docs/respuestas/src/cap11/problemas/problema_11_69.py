"""Problema 11.69 (Alexander y Sadiku, 3.ª ed., sección 11.8): factor de potencia de una carga y su corrección.

Una carga de 10 + j12 Ω a 120 V rms y 60 Hz. S = Vrms²/Z*; fp = P/|S|. Para fp unitario, el capacitor en
paralelo aporta Qc = Q: C = Q/(ωVrms²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vrms, omega = 120.0, 2 * math.pi * 60
    S = Vrms**2 / (10 + 12j).conjugate()
    return {
        'a) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
        'b) P [W]': S.real,
        'c) C [F]': S.imag / (omega * Vrms**2),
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

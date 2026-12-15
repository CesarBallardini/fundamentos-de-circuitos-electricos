"""Ejemplo 11.11 (Alexander y Sadiku, 3.ª ed., sección 11.6, p. 475): potencia compleja de una carga.

v(t) = 60 cos(ωt − 10°) V e i(t) = 1.5 cos(ωt + 50°) A. Con fasores eficaces, S = Vrms·Irms*; |S|, P y Q son
su módulo y sus partes; fp = P/|S|, adelantado si Q < 0. La impedancia es Z = V/I (los dos de pico, o los dos
eficaces).

Respuesta del libro: S = 22.5 − j38.97 VA (45 VA, 22.5 W, −38.97 VAR), fp = 0.5 adelantado, Z = 40∠−60° Ω.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = cmath.rect(60, math.radians(-10))  # V, pico
    I_carga = cmath.rect(1.5, math.radians(50))  # A, pico
    S = (V / math.sqrt(2)) * (I_carga / math.sqrt(2)).conjugate()
    return {
        'S [VA]': S,
        '|S| [VA]': abs(S),
        'P [W]': S.real,
        'Q [VAR]': S.imag,
        'fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
        'Z [Ω]': V / I_carga,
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

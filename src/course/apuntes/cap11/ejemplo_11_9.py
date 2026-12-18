"""Ejemplo 11.9 (Alexander y Sadiku, 3.ª ed., sección 11.5, p. 472): potencia aparente y fp de una carga en serie.

v(t) = 120 cos(100πt − 20°) V e i(t) = 4 cos(100πt + 10°) A en una carga en serie. |S| = Vrms·Irms;
fp = cos(θv − θi), adelantado porque la corriente adelanta. Z = V/I = 30∠−30° Ω: la parte real es el resistor y la
reactancia negativa, −15 Ω, es un capacitor de C = 1/(ω·15).

Respuesta del libro: S = 240 VA, fp = 0.866 adelantado, R = 25.98 Ω, C = 212.2 µF.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = cmath.rect(120, math.radians(-20))  # V, pico
    I_carga = cmath.rect(4, math.radians(10))  # A, pico
    omega = 100 * math.pi  # rad/s
    Z = V / I_carga
    fp = math.cos(cmath.phase(V) - cmath.phase(I_carga))
    return {
        '|S| [VA]': abs(V) / math.sqrt(2) * abs(I_carga) / math.sqrt(2),
        'fp': fp,
        'fp es': 'adelantado' if Z.imag < 0 else 'atrasado',
        'R [Ω]': Z.real,
        'C [µF]': 1 / (omega * -Z.imag) * 1e6,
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

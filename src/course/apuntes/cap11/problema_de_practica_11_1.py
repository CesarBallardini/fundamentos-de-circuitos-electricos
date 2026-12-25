"""Problema de práctica 11.1 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 461): potencia instantánea y promedio.

La red lineal pasiva de la figura 11.1 tiene v(t) = 80 cos(10t + 20°) V e i(t) = 15 sen(10t + 60°) A, con la
convención pasiva. El seno se pasa a coseno, 15 sen(10t + 60°) = 15 cos(10t − 30°), y con (11.5)
p(t) = ½VmIm cos(θv − θi) + ½VmIm cos(2ωt + θv + θi); el término constante es la potencia promedio.

Respuesta del libro: p(t) = 385.7 + 600 cos(20t − 10°) W, P = 385.7 W.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vm, theta_v = 80.0, 20.0  # V, °
    Im, theta_i = 15.0, 60.0 - 90.0  # A, °: sen(x) = cos(x − 90°)
    w = 10.0  # rad/s
    mitad = 0.5 * Vm * Im
    return {
        'P [W]': mitad * math.cos(math.radians(theta_v - theta_i)),
        'p(t) amplitud [W]': mitad,
        'p(t) frecuencia [rad/s]': 2 * w,
        'p(t) fase [°]': theta_v + theta_i,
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

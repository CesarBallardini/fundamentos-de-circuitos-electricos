"""Ejemplo 11.1 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 461): potencia instantánea y promedio de una red pasiva.

Figura 11.1: una red lineal pasiva con v(t) = 120 cos(377t + 45°) V e i(t) = 10 cos(377t − 10°) A. Por la
identidad cos A cos B = ½[cos(A + B) + cos(A − B)], p(t) = ½VmIm cos(θv − θi) + ½VmIm cos(2ωt + θv + θi): un
término constante, que es la potencia promedio P, y una senoide al doble de la frecuencia.

Respuesta del libro: p(t) = 344.2 + 600 cos(754t + 35°) W, P = 344.2 W (600 cos 55° = 344.15, redondeado).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vm, Im = 120.0, 10.0  # amplitudes de pico [V], [A]
    theta_v, theta_i = 45.0, -10.0  # fases [°]
    omega = 377.0  # rad/s
    P = 0.5 * Vm * Im * math.cos(math.radians(theta_v - theta_i))
    return {
        'P [W]': P,
        'p(t) amplitud [W]': 0.5 * Vm * Im,
        'p(t) frecuencia [rad/s]': 2 * omega,
        'p(t) fase [°]': theta_v + theta_i,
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

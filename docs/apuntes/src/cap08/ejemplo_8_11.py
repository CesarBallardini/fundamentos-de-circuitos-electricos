"""Ejemplo 8.11 (Alexander y Sadiku, 3.ª ed., sección 8.8, pp. 344–346): filtro activo con un seguidor de tensión.

R1 va de vs al nodo 1; R2, del nodo 1 a la entrada no inversora; C1, de esa entrada a tierra; C2, del nodo 1 a la
salida vo, unida a la entrada inversora (seguidor). Las LCK dan
vo'' + (1/(R1C2) + 1/(R2C2))·vo' + vo/(R1R2C1C2) = vs/(R1R2C1C2). Con R1 = R2 = 10 kΩ, C1 = 20 µF, C2 = 100 µF y
vs = 10u(t) mV, los capacitores parten descargados: vo(0) = 0, dvo(0)/dt = 0 y vo(∞) = 10 mV.

Respuesta del libro: vo(t) = 10 − e^(−t)(10 cos 2t + 5 sen 2t) mV.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1, R2, C1, C2 = 10e3, 10e3, 20e-6, 100e-6  # Ω, Ω, F, F
    vs = 10.0  # mV
    a1 = 1 / (R1 * C2) + 1 / (R2 * C2)
    a0 = 1 / (R1 * R2 * C1 * C2)
    alfa, omega0 = a1 / 2, math.sqrt(a0)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    vo_inf = vs  # en régimen no circula corriente por los resistores
    a = 0.0 - vo_inf  # vo(0) = 0
    b = (0.0 + alfa * a) / omega_d  # dvo(0)/dt = 0
    return {
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'ωd [rad/s]': omega_d,
        'vo(∞) [mV]': vo_inf,
        'A [mV]': a,
        'B [mV]': b,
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

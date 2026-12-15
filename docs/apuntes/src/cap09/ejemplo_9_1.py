"""Ejemplo 9.1 (Alexander y Sadiku, 3.ª ed., sección 9.2, p. 375): amplitud, fase, período y frecuencia de una senoide.

En v(t) = 12 cos(50t + 10°) se leen la amplitud Vm = 12 V, la fase φ = 10° y la pulsación ω = 50 rad/s;
el período es T = 2π/ω y la frecuencia f = 1/T.

Respuesta del libro: Vm = 12 V, φ = 10°, ω = 50 rad/s, T = 0.1257 s, f = 7.958 Hz.
"""

import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    Vm, fase, omega = 12.0, 10.0, 50.0  # v(t) = Vm cos(ωt + φ)
    T = 2 * math.pi / omega
    return {'Vm [V]': Vm, 'φ [°]': fase, 'ω [rad/s]': omega, 'T [s]': T, 'f [Hz]': 1 / T}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

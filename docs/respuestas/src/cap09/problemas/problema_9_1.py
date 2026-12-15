"""Problema 9.1 (Alexander y Sadiku, 3.ª ed., sección 9.2): amplitud, período, frecuencia y un valor de una senoide.

v(t) = 50 cos(30t + 10°) V: la amplitud es 50 V, el período T = 2π/ω, la frecuencia f = 1/T, y en t = 10 ms
el argumento vale 0.3 rad + 10°.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vm, omega, fase = 50.0, 30.0, 10.0  # v(t) = Vm cos(ωt + φ)
    T = 2 * math.pi / omega
    return {
        'a) Vm [V]': Vm,
        'b) T [s]': T,
        'c) f [Hz]': 1 / T,
        'd) v(10 ms) [V]': Vm * math.cos(omega * 10e-3 + math.radians(fase)),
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

"""Ejemplo propio 6.1 (apuntes del capítulo 6, sección 6.2): una unidad de un banco de capacitores a 50 Hz.

Una unidad de 5 µF entre fase y neutro de una red de 13.2 kV, 50 Hz: v = Vm cos ωt con Vm = 13.2 kV·√2/√3.
Carga q = C·v (6.1), corriente i = C dv/dt = −ωCVm sen ωt (6.4), energía w = C·v²/2 (6.9) y potencia
p = v·i = −(ωCVm²/2) sen 2ωt. La verificación deriva v(t) numéricamente en un ciclo.

Resultado de los apuntes: ±53.9 mC; Im = 16.93 A (11.97 A eficaces); Wmáx = 290.4 J (media 145.2 J);
pmáx = 91.23 kW.
"""

import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 5e-6  # F
    Vm = 13.2e3 / math.sqrt(3) * math.sqrt(2)  # V, pico de la tensión de fase
    omega = 2 * math.pi * 50  # rad/s
    Im = omega * C * Vm  # A
    W = 0.5 * C * Vm**2  # J
    # Verificación: C por la derivada numérica de v en un ciclo.
    t = np.linspace(0.0, 0.02, 20001)
    i = C * np.gradient(Vm * np.cos(omega * t), t)
    return {
        'Vm [kV]': Vm / 1e3,
        'q máx [mC]': C * Vm * 1e3,
        'Im [A]': Im,
        'I ef [A]': Im / math.sqrt(2),
        'W máx [J]': W,
        'W media [J]': W / 2,
        'p máx [kW]': omega * W / 1e3,
        'Im por derivada numérica [A]': float(np.max(np.abs(i))),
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

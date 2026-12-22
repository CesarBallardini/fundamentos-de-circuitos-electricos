"""Problema de práctica 6.2 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 220): corriente con tensión senoidal.

Un capacitor de 10 µF conectado a una fuente v = 50 sen 2000t V. De (6.4), i = C dv/dt = C·ω·Vm·cos ωt.

Respuesta del libro: cos 2000t A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 10e-6  # F
    Vm, omega = 50.0, 2000.0  # V, rad/s
    Im = C * omega * Vm  # amplitud de i = C dv/dt
    return {'i(t) [A]': f'${Im:g}\\cos 2000t$', 'i máx [A]': Im}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

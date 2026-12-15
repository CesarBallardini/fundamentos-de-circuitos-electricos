"""Ejemplo 6.2 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 220): la corriente de un capacitor con tensión senoidal.

Un capacitor de 5 µF tiene la tensión v = 10 cos 6000t V. Por (6.4), i = C dv/dt = −C·6000·10 sen 6000t: la
amplitud de la corriente es C·ω·Vm, y la corriente es máxima cuando la tensión pasa por cero.

Respuesta del libro: i = −0.3 sen 6000t A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 5e-6  # F
    Vm, omega = 10.0, 6000.0  # V, rad/s
    Im = C * omega * Vm  # amplitud de i = C dv/dt
    return {'i(t) [A]': f'$-{Im:g}\\sin 6000t$', 'i máx [A]': Im}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

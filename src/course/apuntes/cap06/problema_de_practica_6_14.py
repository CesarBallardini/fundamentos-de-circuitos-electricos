"""Problema de práctica 6.14 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 236): diferenciador con entrada en rampa.

Diferenciador de la figura 6.37 con R = 10 kΩ y C = 2 µF; la entrada es vi = 3t V. De (6.37),
vo = −RC·dvi/dt, constante.

Respuesta del libro: −60 mV.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, C, pendiente = 10e3, 2e-6, 3.0  # Ω, F, V/s
    return {'RC [ms]': R * C * 1e3, 'iC [µA]': C * pendiente * 1e6, 'vo [mV]': -R * C * pendiente * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

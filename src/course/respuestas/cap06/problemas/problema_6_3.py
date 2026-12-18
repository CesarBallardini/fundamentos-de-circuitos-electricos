"""Problema 6.3 (Alexander y Sadiku, 3.ª ed., sección 6.2): corriente media de un capacitor.

Capacitor de 40 mF cuya tensión pasa de 160 V a 220 V en 5 s. La corriente media es la carga que entró dividida por
el tiempo: C·Δv/Δt.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 40e-3  # F
    return {'i media [A]': C * (220.0 - 160.0) / 5.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

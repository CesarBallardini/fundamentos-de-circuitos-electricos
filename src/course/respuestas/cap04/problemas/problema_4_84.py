"""Problema 4.84 (Alexander y Sadiku, 3.ª ed., sección 4.10): batería que cae a 10.8 V con 4 Ω.

Una batería de 12 V en vacío cae a 10.8 V con una carga de 4 Ω: i = 10.8/4 y la caída interna de 1.2 V es
RTh·i.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = 10.8 / 4.0
    return {'VTh [V]': 12.0, 'RTh [Ω]': (12.0 - 10.8) / i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

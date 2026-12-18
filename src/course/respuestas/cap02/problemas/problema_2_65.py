"""Problema 2.65 (Alexander y Sadiku, 3.ª ed., sección 2.8): multiplicador de un voltímetro.

Un mecanismo de d'Arsonval de 1 kΩ y 10 mA a plena escala debe medir 50 V: Rn = Vfe/Ife − Rm.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Rn [Ω]': 50.0 / 10e-3 - 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

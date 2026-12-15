"""Problema 6.33 (Alexander y Sadiku, 3.ª ed., sección 6.3): equivalente de Thevenin de una red de capacitores.

Figura 6.65: una fuente de 15 V en serie con 5 F llega al terminal a; entre a y b, 3 F ∥ 2 F. En vacío, divisor
capacitivo: VTh = 15·5/(5 + 5). Con la fuente anulada (un corto), los 5 F quedan en paralelo con 3 F y 2 F.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'VTh [V]': 15 * 5 / (5 + 3.0 + 2.0), 'CTh [F]': 5.0 + 3.0 + 2.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

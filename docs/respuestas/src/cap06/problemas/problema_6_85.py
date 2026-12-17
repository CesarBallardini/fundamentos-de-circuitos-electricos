"""Problema 6.85 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): el elemento que integra una onda.

Una onda cuadrada de ±5 V (semiperíodo 1 ms) debe dar una corriente triangular de 0 a 4 A. Una corriente que es
la integral de la tensión requiere un inductor: v = L di/dt con di/dt = 4 A/1 ms.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'componente': 'reactor (inductor)', 'L [mH]': 5 / (4 / 1e-3) * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

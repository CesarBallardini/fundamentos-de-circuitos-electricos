"""Problema 2.18 (Alexander y Sadiku, 3.ª ed., sección 2.4): corriente y tensión en una malla.

Figura 2.82: una malla con 30 V, un resistor de 3 Ω, una fuente de 10 V (+ hacia a), un resistor de 5 Ω y una
fuente de 8 V (+ arriba), por la que baja I. LTK: 30 + 10 − 8 = (3 + 5)I; Vab se obtiene de la rama de 5 Ω y 8 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I_malla = (30.0 + 10.0 - 8.0) / (3.0 + 5.0)  # A
    return {'I [A]': I_malla, 'Vab [V]': 8.0 + 5.0 * I_malla}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 4.75 (Alexander y Sadiku, 3.ª ed., sección 4.8): resistencia de tres fuentes para 3 mW.

Figura 4.141: las fuentes de 1 V, 2 V y 3 V, cada una con un resistor R en serie, se unen en un nodo con la
carga. Por Millman VTh = (1 + 2 + 3)/3 = 2 V y RTh = R/3; la potencia máxima VTh²/(4RTh) = 3VTh²/(4R) debe ser
3 mW.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vth = (1.0 + 2.0 + 3.0) / 3.0  # Millman, con las tres R iguales
    r = 3.0 * vth**2 / (4.0 * 3e-3)  # VTh²/(4R/3) = 3 mW
    return {'R [kΩ]': r / 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

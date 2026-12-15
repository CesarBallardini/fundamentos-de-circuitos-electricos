"""Problema 2.21 (Alexander y Sadiku, 3.ª ed., sección 2.4): una fuente controlada por tensión en una malla.

Figura 2.85: en serie, la fuente de 15 V, un resistor de 1 Ω, la fuente controlada 2Vx (+ a la izquierda), un
resistor de 5 Ω con la tensión Vx y uno de 2 Ω. Con la corriente i de la malla, Vx = 5i, y la LTK da
15 = i + 2(5i) + 5i + 2i.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = 15.0 / (1.0 + 2.0 * 5.0 + 5.0 + 2.0)  # LTK: 15 = i + 2(5i) + 5i + 2i
    return {'Vx [V]': 5.0 * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

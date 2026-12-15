"""Problema 2.58 (Alexander y Sadiku, 3.ª ed., sección 2.8): la fuente que alimenta una lámpara a su tensión nominal.

Figura 2.122: la fuente Vs, con 40 Ω en serie, alimenta una lámpara (120 V, 0.75 A) en paralelo con 80 Ω. Con
la lámpara a 120 V, la LCK en el paralelo da la corriente de la fuente y la LTK de la malla da Vs.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = 0.75 + 120.0 / 80.0  # lámpara y resistor de 80 Ω, A
    return {'Vs [V]': 120.0 + 40.0 * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

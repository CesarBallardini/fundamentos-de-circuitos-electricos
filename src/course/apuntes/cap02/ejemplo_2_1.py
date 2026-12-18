"""Ejemplo 2.1 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 34): la resistencia de una plancha.

Una plancha toma 2 A de una línea de 120 V. Sin circuito que resolver: la ley de Ohm despejada, R = v/i.

Respuesta del libro: R = 60 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v = 120.0  # tensión de la línea, V
    i = 2.0  # corriente de la plancha, A
    return {'R [Ω]': v / i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

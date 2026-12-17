"""Problema 4.91 (Alexander y Sadiku, 3.ª ed., sección 4.10): rango de un puente con un potenciómetro de 50 Ω.

Figura 4.147: en equilibrio Rx = (R3/R1)·Rp, con Rp entre 0 y 50 Ω. Para que Rp = 50 Ω corresponda al extremo
del rango, R3/R1 = Rx máx/50: a) de 0 a 10 Ω, b) de 0 a 100 Ω. Es válido cualquier par con esa razón; se elige
R1 = 1 kΩ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r1 = 1000.0  # elegido: es válido cualquier par con la razón pedida
    return {
        'a) R1 [Ω]': r1,
        'a) R3 [Ω]': r1 * 10.0 / 50.0,
        'b) R1 [Ω]': r1,
        'b) R3 [Ω]': r1 * 100.0 / 50.0,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

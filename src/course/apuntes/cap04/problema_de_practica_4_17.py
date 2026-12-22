"""Problema de práctica 4.17 (Alexander y Sadiku, 3.ª ed., sección 4.10, p. 159): medir con el puente equilibrado.

Puente de Wheatstone de la figura 4.63 con R1 = R3 = 1 kΩ; el galvanómetro marca cero con R2 = 3.2 kΩ.

Planteo: la condición de equilibrio (4.30), Rx = R3·R2/R1; comprobación: las dos salidas de los divisores son la
misma fracción de v.

Respuesta del libro: Rx = 3.2 kΩ.
"""

import sys


def resolver():
    """La resistencia desconocida y la fracción de v en los dos puntos medios, con la unidad en la clave."""
    r1, r2, r3 = 1.0, 3.2, 1.0  # kΩ
    r_x = r3 / r1 * r2
    return {
        'Rx [kΩ]': r_x,
        'v1/v = v2/v': r2 / (r1 + r2),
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

"""Ejemplo 4.18 (Alexander y Sadiku, 3.ª ed., sección 4.10, pp. 159–160): galvanómetro en un puente desequilibrado.

Figura 4.64: una fuente de 220 V alimenta dos ramas; la izquierda tiene 3 kΩ arriba y 1 kΩ abajo, unidos en a;
la derecha, 400 Ω arriba y 600 Ω abajo, unidos en b; entre a y b, el galvanómetro de 40 Ω. Thevenin desde a-b: con
la fuente en corto, RTh = 3 kΩ ∥ 1 kΩ + 400 ∥ 600 Ω; VTh = v1 − v2, la diferencia de los dos divisores de tensión;
la corriente de a hacia b es I = VTh/(RTh + Rm).

Respuesta del libro: RTh = 990 Ω, VTh = −77 V, I = −74.76 mA (circula de b hacia a).
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    r_th = 3e3 * 1e3 / (3e3 + 1e3) + 400.0 * 600.0 / (400.0 + 600.0)
    v1 = 1e3 / (1e3 + 3e3) * 220.0  # divisor de la izquierda
    v2 = 600.0 / (600.0 + 400.0) * 220.0  # divisor de la derecha
    vth = v1 - v2
    return {'RTh [Ω]': r_th, 'VTh [V]': vth, 'I [mA]': vth / (r_th + 40.0) * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

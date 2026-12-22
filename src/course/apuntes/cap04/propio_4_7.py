"""Ejemplo propio 4.7 (apuntes del capítulo 4, sección 4.10): sensibilidad de un puente casi equilibrado.

Puente alimentado con v = 10 V: R1 = R3 = 1 kΩ arriba; R2 = 2 kΩ abajo a la izquierda (punto P) y Rx abajo a la
derecha (punto Q); el galvanómetro, Rm = 50 Ω, une P con Q y su corriente I va de P hacia Q.

Planteo: Thevenin desde el galvanómetro, VTh = v1 − v2 y RTh = R1 ∥ R2 + R3 ∥ Rx; I = VTh/(RTh + Rm). Con
Rx = 2.1 kΩ y, para la tabla de sensibilidad, 2002 Ω, 2020 Ω y 2200 Ω.

Resultado de los apuntes: con Rx = 2.1 kΩ, VTh = −0.1075 V, RTh = 1344.1 Ω, I = −77.13 µA.
"""

import sys


def thevenin(r_x):
    """VTh [V], RTh [Ω] e I [A] del puente con la resistencia medida r_x [Ω]."""
    v, r1, r2, r3, r_m = 10.0, 1e3, 2e3, 1e3, 50.0
    v_th = v * r2 / (r1 + r2) - v * r_x / (r3 + r_x)
    r_th = r1 * r2 / (r1 + r2) + r3 * r_x / (r3 + r_x)
    return v_th, r_th, v_th / (r_th + r_m)


def resolver():
    """El equivalente con Rx = 2.1 kΩ y la corriente para otros desequilibrios, con la unidad en la clave."""
    v_th, r_th, i = thevenin(2100.0)
    return {
        'VTh [V]': v_th,
        'RTh [Ω]': r_th,
        'I [µA]': i * 1e6,
        'I con 2002 Ω [µA]': thevenin(2002.0)[2] * 1e6,
        'I con 2020 Ω [µA]': thevenin(2020.0)[2] * 1e6,
        'I con 2200 Ω [µA]': thevenin(2200.0)[2] * 1e6,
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

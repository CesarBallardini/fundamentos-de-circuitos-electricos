"""Problema 2.66 (Alexander y Sadiku, 3.ª ed., sección 2.8): un voltímetro de 20 kΩ/V llevado a 50 V.

Un voltímetro de 20 kΩ/V con 10 V de plena escala se lleva a 50 V con un resistor en serie. La corriente de
plena escala es la inversa de la sensibilidad, 50 µA; Rn = 50/Ife − Rm, con Rm = 10/Ife, y su potencia, Ife²·Rn.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i_fe = 1.0 / 20e3  # A
    Rn = 50.0 / i_fe - 10.0 / i_fe  # Ω
    return {'a) Rn [kΩ]': Rn / 1e3, 'b) p [mW]': i_fe**2 * Rn * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

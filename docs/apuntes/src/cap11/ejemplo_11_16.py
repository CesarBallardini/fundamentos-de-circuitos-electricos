"""Ejemplo 11.16 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 484): la lectura de un wattímetro.

Figura 11.32: la fuente de 150∠0° V rms alimenta, por 12 Ω y j10 Ω en serie, la bobina de corriente del
wattímetro y detrás la carga 8 − j6 Ω; la bobina de tensión está sobre la carga. El wattímetro indica
Re(VL·I*), la potencia promedio de la carga: VL por divisor de tensión y SL = |VL|²/ZL*.

Respuesta del libro: P = 432.7 W (S de la carga, 432.7 − j324.5 VA; el libro imprime 423.7 − j324.6 VA, errata).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs = 150.0  # V rms
    Z_serie, Z_carga = 12 + 10j, 8 - 6j  # Ω
    VL = Vs * Z_carga / (Z_serie + Z_carga)  # divisor de tensión
    I_carga = Vs / (Z_serie + Z_carga)  # la corriente de la bobina de corriente
    S_carga = abs(VL) ** 2 / Z_carga.conjugate()
    return {'S carga [VA]': S_carga, 'P wattímetro [W]': (VL * I_carga.conjugate()).real}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

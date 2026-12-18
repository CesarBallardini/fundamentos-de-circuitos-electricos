"""Ejemplo 5.12 (Alexander y Sadiku, 3.ª ed., sección 5.10, pp. 196–197): convertidor digital-analógico de cuatro bits.

Figura 5.36 b): un sumador inversor con Rf = 10 kΩ y entradas V1 a V4 (de 0 o 1 V según su bit) por
R1 = 10 kΩ, R2 = 20 kΩ, R3 = 40 kΩ y R4 = 80 kΩ. Por (5.23), −Vo = V1 + 0.5V2 + 0.25V3 + 0.125V4: cada palabra
[V1V2V3V4] da 0.125 V por unidad del número binario que representa.

Respuesta del libro: −Vo = 0, 0.125, 0.25, … , 1.875 V para las palabras 0000 a 1111 (tabla 5.2).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Rf = 10e3
    R = [10e3, 20e3, 40e3, 80e3]  # R1 (bit más significativo) a R4 (menos significativo)
    salida = {}
    for N in range(16):
        bits = f'{N:04b}'  # [V1 V2 V3 V4], cada bit de 0 o 1 V
        salida[f'−Vo ({bits}) [V]'] = sum(Rf / r * int(b) for r, b in zip(R, bits, strict=True))
    return salida


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

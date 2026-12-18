"""Problema 2.69 (Alexander y Sadiku, 3.ª ed., sección 2.8): un voltímetro de 100 kΩ sobre tres resistores.

Figura 2.129: Vs = 40 V, Rs = 10 kΩ y R1 = 20 kΩ en serie con R2, sobre el que está Vo. Se compara Vo sin
medidor y con un voltímetro modelado por 100 kΩ en paralelo con R2, para R2 = 1 kΩ, 10 kΩ y 100 kΩ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    resultado = {}
    for inciso, R2 in (('a', 1e3), ('b', 10e3), ('c', 100e3)):
        R2m = 1.0 / (1.0 / R2 + 1.0 / 100e3)  # R2 con el medidor en paralelo
        resultado[f'{inciso}) Vo sin medidor [V]'] = 40.0 * R2 / (30e3 + R2)
        resultado[f'{inciso}) Vo con medidor [V]'] = 40.0 * R2m / (30e3 + R2m)
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

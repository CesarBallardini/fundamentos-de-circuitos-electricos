"""Problema 13.95 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): diez focos con un 7200/120 V.

Transformador de 7200/120 V que alimenta diez focos de 144 Ω en paralelo: n = 1/60; los diez focos son
14.4 Ω, I2 = 120/14.4 e I1 = nI2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = 120 / 7200
    I2 = 120 / (144 / 10)
    return {'n': n, 'I1 [A]': n * I2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

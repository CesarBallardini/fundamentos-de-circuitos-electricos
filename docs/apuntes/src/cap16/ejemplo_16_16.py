"""Ejemplo 16.16 (Alexander y Sadiku, 3.ª ed., sección 16.6, p. 743): un filtro de segundo orden con un amplificador.

Con Y1 = 1/R1, Y2 = sC1, Y3 = 1/R2 e Y4 = sC2 en la topología del seguidor,

    Vo/Vs = [1/(R1R2C1C2)]/[s² + s(R1 + R2)/(R1R2C1) + 1/(R1R2C1C2)]

e igualando con 10⁶/(s² + 100s + 10⁶): (R1 + R2)/(R1R2C1) = 100 y 1/(R1R2C1C2) = 10⁶. Hay dos ecuaciones y
cuatro incógnitas: se eligen R1 = R2 = 10 kΩ.

Respuesta del libro: R1 = R2 = 10 kΩ, C1 = 2 µF y C2 = 5 nF.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1 = R2 = 10e3  # elegidos
    C1 = (R1 + R2) / (100.0 * R1 * R2)  # (R1 + R2)/(R1·R2·C1) = 100
    C2 = 1.0 / (1e6 * R1 * R2 * C1)  # 1/(R1·R2·C1·C2) = 10⁶
    return {
        'C1 [µF]': C1 * 1e6,
        'C2 [nF]': C2 * 1e9,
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

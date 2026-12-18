"""Problema 14.103 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): compensador de adelanto.

R1 en paralelo con C en serie y R2 a la salida: divisor de tensión con Z = R1/(1 + sR1C) contra R2,
H = R2/(R2 + Z) = R2(1 + sR1C)/(R1 + R2 + sR1R2C). Cero en 1/(R1C) y polo en (R1 + R2)/(R1R2C), más alto: adelanta
la fase. La expresión se escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'H(s)': r'$\frac{R_2(1 + sR_1C)}{R_1 + R_2 + sR_1R_2C}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

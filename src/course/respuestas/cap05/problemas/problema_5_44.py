"""Problema 5.44 (Alexander y Sadiku, 3.ª ed., sección 5.6): dos entradas a la entrada no inversora.

Figura 5.78: R3 va de la entrada inversora a tierra y R4 a la salida; v1 y v2 llegan por R1 y R2 a la
entrada no inversora. Como no entra corriente, vp = (R2v1 + R1v2)/(R1 + R2) (Millman) y vo = (1 + R4/R3)vp. La
respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'vo': r'$\dfrac{R_3+R_4}{R_3(R_1+R_2)}(R_2v_1+R_1v_2)$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

"""Problema 5.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): fuente de corriente controlada.

Figura 5.110: vi llega por R1 a la entrada inversora (R3 a la salida); de la salida, R4 va al nodo B, que
es la entrada no inversora y tiene R2 y la carga RL a tierra. Con vn = vB = iL·RL, las LCK en la entrada
inversora y en B dan iL en general; iL no depende de RL si R3/R1 = R4/R2, y entonces iL = −vi/R2. La condición
que anula RL es R1R4 = R2R3; la impresa, R1R2 = R3R4, no la anula salvo que además R2 = R4. Las respuestas son
expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'A [S]': r'$-\dfrac{1}{R_2}$',
        'iL en general': r'$\dfrac{R_3v_i/R_1}{R_L\left(R_3/R_1-R_4/R_2\right)-R_4}$',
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

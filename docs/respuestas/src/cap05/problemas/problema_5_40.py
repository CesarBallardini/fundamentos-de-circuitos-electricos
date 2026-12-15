"""Problema 5.40 (Alexander y Sadiku, 3.ª ed., sección 5.6): tres entradas a la entrada no inversora.

Figura 5.77: v1, v2 y v3, cada una con un resistor R en serie, llegan a la entrada no inversora; el no
inversor tiene R1 de la salida a la entrada inversora y R2 de ésta a tierra. Por Millman, la entrada no
inversora queda en el promedio (v1 + v2 + v3)/3, que el no inversor multiplica por 1 + R1/R2. La respuesta es
una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'vo': r'$\left(1+\dfrac{R_1}{R_2}\right)\dfrac{v_1+v_2+v_3}{3}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

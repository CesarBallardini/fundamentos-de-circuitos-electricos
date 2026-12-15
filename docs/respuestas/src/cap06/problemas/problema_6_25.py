"""Problema 6.25 (Alexander y Sadiku, 3.ª ed., sección 6.3): divisores capacitivos de tensión y de corriente.

a) Dos capacitores en serie con una fuente vs: llevan la misma carga q = Ceq·vs, con Ceq = C1C2/(C1 + C2), y
v1 = q/C1. b) Dos capacitores en paralelo con una fuente is: tienen la misma tensión, i_k = C_k dv/dt y
dv/dt = is/(C1 + C2). Las respuestas son fórmulas: el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # a) v1 = q/C1 con q = C1C2/(C1 + C2)·vs; b) i1 = C1·dv/dt con dv/dt = is/(C1 + C2).
    return {
        'a) v1': '$v_1=\\dfrac{C_2}{C_1+C_2}v_s$',
        'a) v2': '$v_2=\\dfrac{C_1}{C_1+C_2}v_s$',
        'b) i1': '$i_1=\\dfrac{C_1}{C_1+C_2}i_s$',
        'b) i2': '$i_2=\\dfrac{C_2}{C_1+C_2}i_s$',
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

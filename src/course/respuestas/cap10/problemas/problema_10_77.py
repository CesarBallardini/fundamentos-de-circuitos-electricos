"""Problema 10.77 (Alexander y Sadiku, 3.ª ed., sección 10.7): función de transferencia de un no inversor con RC.

Figura 10.120: la fuente Vs con R1 llega a la entrada +, de la que baja C1 a tierra; de la entrada − a tierra hay
R3, y la realimentación es R2 en paralelo con C2.

VP = Vs/(1 + jωR1C1) y Vo = VP(1 + Zf/R3), con Zf = R2/(1 + jωR2C2). La respuesta es una expresión: el
programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Vo/Vs': r'$\dfrac{R_2+R_3+j\omega R_2R_3C_2}{R_3(1+j\omega R_1C_1)(1+j\omega R_2C_2)}$',
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

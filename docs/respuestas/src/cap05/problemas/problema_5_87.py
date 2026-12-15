"""Problema 5.87 (Alexander y Sadiku, 3.ª ed., sección 5.10): no inversor seguido de un amplificador de diferencia.

Figura 5.105: v1 entra a un no inversor (R1 a tierra, R2 de realimentación), vo1 = (1 + R2/R1)v1; vo1 llega
por R3 a la entrada inversora del segundo amplificador, que tiene R4 de realimentación y v2 en su entrada no
inversora. La segunda etapa da vo = (1 + R4/R3)v2 − (R4/R3)vo1, y es un restador si los coeficientes de v1 y v2
son iguales y opuestos. Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'vo': (r'$\left(1+\dfrac{R_4}{R_3}\right)v_2-\dfrac{R_4}{R_3}\left(1+' r'\dfrac{R_2}{R_1}\right)v_1$'),
        'como restador': (
            r'$\dfrac{R_4}{R_3}=\dfrac{R_1}{R_2}$, que da $v_o=\left(1+' r'\dfrac{R_1}{R_2}\right)(v_2-v_1)$'
        ),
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

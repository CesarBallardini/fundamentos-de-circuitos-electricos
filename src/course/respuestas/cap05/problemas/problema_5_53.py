"""Problema 5.53 (Alexander y Sadiku, 3.ª ed., sección 5.7): tres amplificadores de diferencia.

Figura 5.81. a) El básico, con R1 en cada entrada y R2 en la realimentación y de la entrada no inversora a
tierra: vo/vi = R2/R1. b) Cada R1 partida en dos mitades, con RG entre los puntos medios: por simetría, cada
mitad de entrada ve RG/2 hasta el punto medio, y el equivalente de Thevenin da vo/vi = (R2/R1)/(1 + R1/(2RG)).
c) R1 en cada entrada y cada R2 partida en dos mitades, con RG entre sus puntos medios: las LCK en los puntos
medios y en las entradas dan vo/vi = −(R2/R1)(1 + R2/(2RG)); el signo menos resulta de la polaridad de vi en la
figura. Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'a) vo/vi': r'$\dfrac{R_2}{R_1}$',
        'b) vo/vi': r'$\dfrac{R_2}{R_1}\,\dfrac{1}{1+R_1/(2R_G)}$',
        'c) vo/vi': r'$-\dfrac{R_2}{R_1}\left(1+\dfrac{R_2}{2R_G}\right)$',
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

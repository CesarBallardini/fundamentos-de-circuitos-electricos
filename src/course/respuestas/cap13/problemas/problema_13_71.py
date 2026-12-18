"""Problema 13.71 (Alexander y Sadiku, 3.ª ed., sección 13.6): impedancia de entrada de un autotransformador.

Autotransformador con la entrada sobre todo el devanado (N1 + N2 vueltas) y la carga ZL sobre las N2
vueltas de abajo. V1/V2 = (N1 + N2)/N2 e I1/I2 = N2/(N1 + N2), de modo que Zent = V1/I1 = [(N1 + N2)/N2]²·V2/I2.
La respuesta es una fórmula.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'Zent': '$(1 + N_1/N_2)^2 Z_L$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

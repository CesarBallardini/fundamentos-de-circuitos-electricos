"""Problema 13.44 (Alexander y Sadiku, 3.ª ed., sección 13.5): un transformador ideal no transmite la cd.

Una fuente de cd Vo con R en el primario (punto arriba) y una de Vm cos ωt en el secundario (punto abajo,
+ arriba), ideal 1:n. Por superposición: la cd no se transmite (el primario es un cortocircuito para ella) y da Vo/R
sólo en el primario; en ca, v1 = −v2/n = −(Vm/n)cos ωt, i1 = (Vm/(nR))cos ωt e i2 = i1/n. Las respuestas son
fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'i1(t) [A]': r'$V_o/R + V_m\cos(\omega t)/(nR)$',
        'i2(t) [A]': r'$V_m\cos(\omega t)/(n^2R)$',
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

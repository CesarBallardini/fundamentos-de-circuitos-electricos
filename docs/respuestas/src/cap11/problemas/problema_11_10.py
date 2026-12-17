"""Problema 11.10 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia de los resistores de dos amplificadores.

Un seguidor copia la fuente vs = Vo cos ωt; un segundo amplificador ideal tiene su entrada + en la fuente, un
resistor R de la salida del seguidor a su entrada −, otro de realimentación de su salida a su entrada − y un
tercero de la fuente a su salida. Con amplificadores ideales, la salida del seguidor, la entrada − y la salida del
segundo valen todas Vs: ninguna R tiene tensión y la potencia es nula para todo R, Vo y ω. Se calcula con R = 1 kΩ y
Vo = 1 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, Vs = 1e3, 1.0  # Ω, V (cualquier valor da el mismo resultado)
    V_seguidor = Vs  # salida del seguidor
    Vn = Vs  # entrada − del segundo: cortocircuito virtual con su entrada +
    Vo2 = 2 * Vn - V_seguidor  # LCK en la entrada −: (V_seguidor − Vn)/R + (Vo2 − Vn)/R = 0
    caidas = [V_seguidor - Vn, Vn - Vo2, Vs - Vo2]  # tensión de cada resistor
    return {'P total resistores [W]': sum(0.5 * v**2 / R for v in caidas)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

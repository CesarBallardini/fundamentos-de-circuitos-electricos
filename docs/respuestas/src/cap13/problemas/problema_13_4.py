"""Problema 13.4 (Alexander y Sadiku, 3.ª ed., sección 13.2): inductancia equivalente en serie y en paralelo.

a) L1 y L2 en serie, con la corriente entrando por los dos puntos: v = (L1 + M)di/dt + (L2 + M)di/dt, de
modo que Leq = L1 + L2 + 2M. b) En paralelo, con los dos puntos en el borne superior: v = L1 di1/dt + M di2/dt =
M di1/dt + L2 di2/dt. Despejando, di1/dt = (L2 − M)v/(L1L2 − M²) y di2/dt = (L1 − M)v/(L1L2 − M²), y
Leq = v/(di1/dt + di2/dt). Las respuestas son fórmulas: el programa las imprime.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'Leq a) [H]': '$L_1 + L_2 + 2M$', 'Leq b) [H]': '$(L_1L_2 - M^2)/(L_1 + L_2 - 2M)$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()

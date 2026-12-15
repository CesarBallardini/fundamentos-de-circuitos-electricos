"""Problema 7.76 (Alexander y Sadiku, 3.ª ed., sección 7.8): el problema 7.49 resuelto por simulación.

Un pulso de 2 A entre 0 y 1 s, en paralelo con 4 Ω, alimenta por 6 Ω el capacitor de 0.5 F, descargado. El pulso
es 2u(t) − 2u(t − 1): el capacitor se carga hacia el Thevenin 2·4 = 8 V con τ = (4 + 6)·0.5 s y, desde t = 1, se
descarga desde v(1) con la misma τ. El problema pide resolverlo por simulación: la netlist es el .tran.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tau = (4.0 + 6.0) * 0.5
    v_inf = 2.0 * 4.0
    v1 = v_inf * (1.0 - math.exp(-1.0 / tau))
    return {
        'τ [s]': tau,
        'v(t), 0 < t < 1 [V]': f'${v_inf:.4g} - {v_inf:.4g}e^{{-t/{tau:.4g}}}$',
        'v(1) [V]': v1,
        'v(t), t > 1 [V]': f'${v1:.4g}e^{{-(t-1)/{tau:.4g}}}$',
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

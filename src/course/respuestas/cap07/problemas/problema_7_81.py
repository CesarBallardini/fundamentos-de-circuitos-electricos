"""Problema 7.81 (Alexander y Sadiku, 3.ª ed., sección 7.8): el problema 7.65 resuelto por simulación.

Un pulso de 10 V entre 0 y 1 s con 5 Ω llega al nodo a, con 20 Ω y 2 H (i) a tierra; el inductor parte sin
corriente. Del lado de la fuente, el Thevenin es 10·20/25 V con 5 ∥ 20 Ω: la corriente sube hacia VTh/RTh con
τ = L/RTh y, desde t = 1, se descarga desde i(1) con la misma τ. El problema pide resolverlo por simulación: la
netlist es el .tran.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    VTh, RTh = 10.0 * 20.0 / 25.0, par(5.0, 20.0)
    tau = 2.0 / RTh
    i_inf = VTh / RTh
    i1 = i_inf * (1.0 - math.exp(-1.0 / tau))
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'i(t), 0 < t < 1 [A]': f'${i_inf:.4g} - {i_inf:.4g}e^{{-{k:.4g}t}}$',
        'i(1) [A]': i1,
        'i(t), t > 1 [A]': f'${i1:.4g}e^{{-{k:.4g}(t-1)}}$',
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

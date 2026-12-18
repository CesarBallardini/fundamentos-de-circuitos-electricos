"""Problema 7.45 (Alexander y Sadiku, 3.ª ed., sección 7.5): capacitor con valor inicial y un Thevenin.

La fuente vs = 6u(t) V con 20 kΩ llega al nodo a, con 40 Ω a tierra; de a, 10 kΩ llevan al capacitor de 3 µF,
con vo(0) = 1 V. El capacitor ve el Thevenin 6·40/(20 000 + 40) V con 10 kΩ + 20 kΩ ∥ 40 Ω; se usa el 40 Ω impreso.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    VTh = 6.0 * 40.0 / (20e3 + 40.0)
    RTh = 10e3 + par(20e3, 40.0)
    tau = RTh * 3e-6
    vo0 = 1.0
    return {
        'τ [s]': tau,
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': VTh,
        'vo(t) [V]': f'${VTh:.4g} + {vo0 - VTh:.4g}e^{{-{1 / tau:.4g}t}}$',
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

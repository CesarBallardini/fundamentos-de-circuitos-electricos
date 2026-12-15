"""Problema 7.7 (Alexander y Sadiku, 3.ª ed., sección 7.2): un divisor que cambia de carga.

12 V con 20 kΩ llegan al capacitor de 2 mF; una llave en el nodo del capacitor lo pasa de 40 kΩ a 30 kΩ en t = 0,
así que la fuente sigue conectada. vo(0) es el divisor 40/(20 + 40) de 12 V, vo(∞) el divisor 30/(20 + 30), y el
capacitor ve 20 kΩ ∥ 30 kΩ: τ = (20 k ∥ 30 k)·C.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo0 = 12.0 * 40e3 / (20e3 + 40e3)
    vo_inf = 12.0 * 30e3 / (20e3 + 30e3)
    tau = par(20e3, 30e3) * 2e-3
    return {
        'τ [s]': tau,
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': vo_inf,
        'vo(t) [V]': f'${vo_inf:.4g} + {vo0 - vo_inf:.4g}e^{{-t/{tau:.4g}}}$',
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

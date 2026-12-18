"""Problema 11.80 (Alexander y Sadiku, 3.ª ed., sección 11.9): corriente y lectura de un wattímetro.

110 V rms sobre una carga de |Z| = 6.4 Ω con fp 0.825. Irms = Vrms/|Z|; el wattímetro lee
P = Vrms Irms fp (el signo del ángulo, ±cos⁻¹0.825, no cambia la lectura).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Irms = 110 / 6.4
    return {'a) I rms [A]': Irms, 'b) P wattímetro [W]': 110 * Irms * 0.825}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
